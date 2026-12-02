"""
remote_plot.py

Run a calibration/analysis plotting script ON the cluster (barbieri or any other
compute.remotes host), next to the SimulationArchive .bin files, and copy only
the figures it produced back to this laptop. The .bin archives (GBs each) never
leave the cluster.

    # RMS e / RMS inc overlays of every finished 1000TP Lorentzian run
    python src/launch/remote_plot.py calibration/plot_lorentzian_rms_e_overlay.py 1000TP
    python src/launch/remote_plot.py calibration/plot_lorentzian_rms_inc_overlay.py 1000TP

    # several scripts, in order (use -- between scripts' own arguments)
    python src/launch/remote_plot.py --script calibration/plot_a.py --script calibration/plot_b.py

    python src/launch/remote_plot.py --detach SCRIPT [ARGS]   # keep running if the SSH link drops
    python src/launch/remote_plot.py --fetch-only             # pull results of an earlier/detached run
    python src/launch/remote_plot.py --dry-run SCRIPT [ARGS]  # print the plan, do nothing

What happens:
  1. src/ and the calibration/*.py scripts are rsynced to <remote_dir> (so the
     cluster runs exactly the code on this laptop, uncommitted edits included;
     nothing is deleted there, outputs/ is never touched);
  2. a marker file is touched on the cluster, then the script(s) run there in
     the project's conda env (MPLBACKEND=Agg) with cwd = <remote_dir>/calibration;
  3. every .png/.md/.csv/.txt under calibration/ that is newer than the marker
     is rsynced back into this checkout's calibration/ (same relative paths).
     A pulled file replaces a local file of the same name -- that is the point
     (regenerated figure); use git to keep the old one if you want it.

Logs of each remote run are kept in <remote_dir>/logs/remote_plot/ on the cluster.
Uses SSH BatchMode (needs the SSH key already registered, like fetch_outputs.py).
"""

import argparse
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

_SRC_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _SRC_DIR)

import run_log  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
MARKER = "calibration/.remote_plot_marker"
RESULT_GLOBS = ("*.png", "*.md", "*.csv", "*.txt")
DEFAULT_TARGET = "barbieri"


def ssh_opts(remote_cfg):
    return ["-o", "BatchMode=yes", "-o", "ConnectTimeout=15",
            "-o", "ServerAliveInterval=30", "-o", "ServerAliveCountMax=20",
            *remote_cfg["ssh_opts"]]


def user_host(remote_cfg):
    return f"{remote_cfg['username']}@{remote_cfg['host']}"


def remote_path(remote_cfg, rel=""):
    return remote_cfg["remote_dir"].rstrip("/") + ("/" + rel if rel else "")


def sh_path(path):
    """Quote for the remote shell, but let a leading ~/ expand."""
    return '"$HOME"/' + shlex.quote(path[2:]) if path.startswith("~/") else shlex.quote(path)


def ssh_cmd(remote_cfg, script):
    return ["ssh", *ssh_opts(remote_cfg), user_host(remote_cfg), "bash", "-l", "-s"], script


def run_ssh(remote_cfg, script, check=True):
    cmd, stdin = ssh_cmd(remote_cfg, script)
    r = subprocess.run(cmd, input=stdin, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f"remote command failed (exit {r.returncode})")
    return r.returncode


def rsync_base(remote_cfg):
    return ["rsync", "-a", "-e", " ".join(["ssh", *ssh_opts(remote_cfg)])]


def sync_code(remote_cfg, dry_run=False):
    """Push src/ and calibration/*.py (no deletes; never outputs/)."""
    dest = f"{user_host(remote_cfg)}:{remote_path(remote_cfg)}/"
    cmds = [
        [*rsync_base(remote_cfg), "--exclude", "__pycache__/", "--exclude", "*.pyc",
         f"{REPO_ROOT}/src", dest],
        [*rsync_base(remote_cfg), "--include", "*.py", "--exclude", "*",
         f"{REPO_ROOT}/calibration/", dest + "calibration/"],
    ]
    for cmd in cmds:
        print("  $", " ".join(shlex.quote(c) for c in cmd))
        if not dry_run and subprocess.run(cmd).returncode != 0:
            raise SystemExit("could not sync code to the cluster")


def remote_script(remote_cfg, scripts, detach_log=None):
    """Shell script (fed to `bash -s` over ssh) that runs the plot jobs."""
    rd = sh_path(remote_path(remote_cfg))
    env = shlex.quote(remote_cfg.get("conda_env", "debris_pipeline"))
    stamp = time.strftime("%Y%m%d_%H%M%S")
    lines = [
        "set -e",
        f"cd {rd}",
        'source "$(conda info --base)/etc/profile.d/conda.sh"',
        f"conda activate {env}",
        "export MPLBACKEND=Agg PYTHONUNBUFFERED=1",
        "mkdir -p logs/remote_plot",
        f"touch {MARKER}",
        "cd calibration",
    ]
    for i, argv in enumerate(scripts):
        log = f"../logs/remote_plot/{stamp}_{i}_{Path(argv[0]).stem}.log"
        lines.append(f"echo '>>> python {' '.join(argv)}  (log: logs/remote_plot/{Path(log).name})'")
        lines.append(f"python {' '.join(shlex.quote(a) for a in argv)} 2>&1 | tee {log}")
        lines.append("test ${PIPESTATUS[0]} -eq 0")
    lines.append("echo '>>> remote plotting finished'")
    return "\n".join(lines) + "\n"


def run_remote(remote_cfg, scripts, detach=False, session="remote_plot"):
    body = remote_script(remote_cfg, scripts)
    if not detach:
        run_ssh(remote_cfg, body)
        return
    # Detached: run under tmux so a dropped SSH link doesn't kill it.
    rd = sh_path(remote_path(remote_cfg))
    launcher = (
        f"cd {rd}\nmkdir -p logs/remote_plot\n"
        f"cat > logs/remote_plot/_job_{session}.sh <<'JOB_EOF'\n{body}JOB_EOF\n"
        f"tmux has-session -t {session} 2>/dev/null && "
        f"{{ echo 'tmux session {session} is already running; wait for it or kill it'; exit 1; }}\n"
        f"tmux new-session -d -s {session} 'bash -l logs/remote_plot/_job_{session}.sh; echo; echo done; sleep 5'\n"
        f"echo 'started in tmux session {session} on the cluster'\n"
    )
    run_ssh(remote_cfg, launcher)
    print("Check with:  ssh", user_host(remote_cfg), f"tmux ls   (gone when finished)\n"
          "Then pull the figures with:  python src/launch/remote_plot.py --fetch-only")


def fetch_results(remote_cfg, dry_run=False):
    """Pull every result file newer than the marker into this checkout's calibration/."""
    rd = sh_path(remote_path(remote_cfg))
    names = " -o ".join(f"-name {shlex.quote(g)}" for g in RESULT_GLOBS)
    list_script = (
        f"cd {rd}/calibration || exit 1\n"
        f"[ -f .remote_plot_marker ] || {{ echo 'NO_MARKER' >&2; exit 2; }}\n"
        f"find . -maxdepth 2 -type f \\( {names} \\) -newer .remote_plot_marker | sed 's|^\\./||'\n"
    )
    cmd, stdin = ssh_cmd(remote_cfg, list_script)
    r = subprocess.run(cmd, input=stdin, text=True, capture_output=True)
    if r.returncode == 2:
        raise SystemExit("no marker on the cluster: nothing has been run with remote_plot.py yet")
    if r.returncode != 0:
        raise SystemExit(f"could not list results on the cluster: {r.stderr.strip()}")
    files = [f for f in r.stdout.splitlines() if f]
    if not files:
        print("no new result files on the cluster")
        return []
    print("results to copy back:")
    for f in files:
        print("  calibration/" + f)
    if dry_run:
        return files
    src = f"{user_host(remote_cfg)}:{remote_path(remote_cfg)}/calibration/"
    cmd = [*rsync_base(remote_cfg), "--files-from=-", src, f"{REPO_ROOT / 'calibration'}/"]
    if subprocess.run(cmd, input="\n".join(files) + "\n", text=True).returncode != 0:
        raise SystemExit("copying results back failed; rerun with --fetch-only")
    print(f"copied {len(files)} file(s) into calibration/")
    return files


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Run plotting scripts on the cluster and copy the figures back.",
        epilog="Positional form: SCRIPT [ARGS...] runs one script. Use --script (repeatable) for several.")
    p.add_argument("command", nargs=argparse.REMAINDER,
                   help="SCRIPT [ARGS...], paths relative to the repo root (e.g. calibration/plot_x.py)")
    p.add_argument("--script", action="append", default=[], metavar="'SCRIPT ARGS'",
                   help="quoted script + args; repeat to run several in order")
    p.add_argument("--target", default=DEFAULT_TARGET, help=f"compute.remotes name (default {DEFAULT_TARGET})")
    p.add_argument("--detach", action="store_true", help="run in tmux on the cluster; fetch later")
    p.add_argument("--fetch-only", action="store_true", help="only copy results back")
    p.add_argument("--session", default="remote_plot", help="tmux session name for --detach (use different names to run jobs in parallel)")
    p.add_argument("--no-sync", action="store_true", help="don't push local code first")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)

    remotes = run_log.known_remotes()
    if args.target not in remotes:
        raise SystemExit(f"no compute.remotes entry named {args.target!r} "
                         f"(have: {', '.join(sorted(remotes))})")
    cfg = remotes[args.target]

    jobs = [shlex.split(s) for s in args.script]
    if args.command:
        jobs.append(args.command)
    if not jobs and not args.fetch_only:
        p.error("give a script to run, or --fetch-only")

    # Scripts run with cwd = calibration/, so strip a leading calibration/ and
    # check each exists locally (it is what gets pushed).
    norm = []
    for job in jobs:
        script = job[0]
        path = (REPO_ROOT / script).resolve()
        if not path.is_file() or REPO_ROOT / "calibration" not in path.parents:
            raise SystemExit(f"{script}: must be an existing file under calibration/")
        norm.append([path.name, *job[1:]])

    if not args.fetch_only:
        print(f"== {args.target}: syncing code")
        if not args.no_sync:
            sync_code(cfg, args.dry_run)
        print(f"== {args.target}: running {len(norm)} script(s)"
              f"{' (detached)' if args.detach else ''}")
        if args.dry_run:
            print(remote_script(cfg, norm))
        else:
            run_remote(cfg, norm, args.detach, args.session)
            if args.detach:
                return
    if args.dry_run and not args.fetch_only:
        print(f"== {args.target}: (dry run: would then fetch new figures)")
        return
    print(f"== {args.target}: fetching figures")
    fetch_results(cfg, args.dry_run)


if __name__ == "__main__":
    main()

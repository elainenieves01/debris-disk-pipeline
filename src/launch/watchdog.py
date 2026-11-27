"""
watchdog.py

Bring interrupted simulations back after a power outage or reboot, with no one
at the keyboard. Runs from cron on each compute machine (barbieri, the work
computer): once at boot and every 15 minutes.

    python src/launch/watchdog.py                  # check every watched run, restart the dead ones
    python src/launch/watchdog.py --dry-run        # say what it would do
    python src/launch/watchdog.py --list           # what is watched, and its state
    python src/launch/watchdog.py --adopt-running  # start watching runs that are going right now
    python src/launch/watchdog.py --stop <run>     # stop a run ON PURPOSE (and stop watching it)
    python src/launch/watchdog.py --unwatch <run>  # stop watching, leave the run alone

Only WATCHED runs are ever restarted. A run becomes watched when it is launched
with launch_tmux.sh / launch_slurm.sh (they call `--watch`), or via
--adopt-running. Old test folders that merely have a run_metadata.yaml and no
outcome are never touched.

For each watched run:
  * outcome recorded in run_metadata.yaml  -> finished (or failed): unwatched, never restarted
  * a tmux session / Slurm job / run_simulation process is alive -> left alone
  * otherwise it was interrupted -> relaunched with the same launch scripts; the
    run itself resumes from its dump_data.json checkpoint (<= one output step lost)

Safety:
  * a run with a .bin but no dump_data.json is NOT restarted (it would start over
    from t=0 on top of existing data) -- it is reported instead
  * at most 3 restarts per run per 6 hours, so a run that crashes on start can't loop
  * a Slurm job stuck queued for 10+ minutes while the node is drained/down is
    cancelled and the run started in tmux instead (this machine's Slurm node has
    stayed drained after power cuts)
  * nothing is ever deleted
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
sys.path.insert(0, os.path.join(_SRC_DIR, "..", "config_io"))

import run_log  # noqa: E402
import push_outputs  # noqa: E402
from provenance import RUN_METADATA_FILENAME  # noqa: E402
from tmux_utils import session_name_for  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
OUTPUTS_DIR = REPO_ROOT / "outputs"
WATCH_DIR = REPO_ROOT / "logs" / "watch"   # logs/ is never rsynced or deleted by the launcher

MAX_RESTARTS = 3
RESTART_WINDOW_S = 6 * 3600
PENDING_GRACE_S = 600
USABLE_NODE_STATES = ("idle", "mixed", "allocated", "mix", "alloc")


def log(msg):
    print(f"{run_log.now_iso()} {msg}", flush=True)


# ---------------------------------------------------------------- decisions

def decide(*, outcome, running, slurm_states, node_ok, queued_age_s, config_found,
           has_dump, has_bin, recent_restarts):
    """Pure decision for one watched run. Returns (action, reason), action one of
    done | running | queued | restart | restart_cancel_pending | skip."""
    # A live process wins over a recorded outcome: a finished run being
    # extended still shows its old outcome for the first seconds.
    if running:
        return "running", ""
    if outcome:
        return "done", f"outcome recorded: {outcome}"
    if slurm_states:
        if node_ok or queued_age_s < PENDING_GRACE_S:
            return "queued", "Slurm job queued"
        pending_reason = "Slurm job queued but no usable node"
        if not config_found:
            return "skip", "config file not found on this machine"
        if has_bin and not has_dump:
            return "skip", "has a .bin but no dump_data.json: would restart from t=0"
        if recent_restarts >= MAX_RESTARTS:
            return "skip", f"restarted {recent_restarts} times in 6 h; giving up for now"
        return "restart_cancel_pending", pending_reason
    if not config_found:
        return "skip", "config file not found on this machine"
    if has_bin and not has_dump:
        return "skip", "has a .bin but no dump_data.json: would restart from t=0"
    if recent_restarts >= MAX_RESTARTS:
        return "skip", f"restarted {recent_restarts} times in 6 h; giving up for now"
    return "restart", "not running"


# ---------------------------------------------------------------- watch list

def marker_path(name):
    return WATCH_DIR / name


def watched_names():
    if not WATCH_DIR.is_dir():
        return []
    return sorted(p.name for p in WATCH_DIR.iterdir()
                  if p.is_file() and not p.name.endswith(".restarts"))


def watch(name, config_rel):
    WATCH_DIR.mkdir(parents=True, exist_ok=True)
    marker_path(name).write_text(f"{config_rel}\n")


def unwatch(name):
    marker_path(name).unlink(missing_ok=True)


def watched_config(name):
    p = marker_path(name)
    return p.read_text().strip() if p.exists() else ""


def restart_times(name):
    p = WATCH_DIR / f"{name}.restarts"
    if not p.exists():
        return []
    out = []
    for ln in p.read_text().split():
        try:
            out.append(float(ln))
        except ValueError:
            pass
    return out


def recent_restarts(name, now=None):
    now = now if now is not None else time.time()
    return sum(1 for t in restart_times(name) if now - t < RESTART_WINDOW_S)


def record_restart(name):
    WATCH_DIR.mkdir(parents=True, exist_ok=True)
    with open(WATCH_DIR / f"{name}.restarts", "a") as f:
        f.write(f"{time.time()}\n")


# ------------------------------------------------------------- state probes

def _run(cmd, timeout=30):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError):
        return None


def tmux_alive(session):
    r = _run(["tmux", "has-session", "-t", session])
    return bool(r) and r.returncode == 0


def slurm_jobs(name):
    """[(job_id, state)] for this run's queued/running Slurm jobs."""
    r = _run(["squeue", "-h", "-n", name, "-o", "%i %T"])
    if not r or r.returncode != 0:
        return []
    jobs = []
    for ln in r.stdout.splitlines():
        parts = ln.split()
        if len(parts) == 2:
            jobs.append((parts[0], parts[1]))
    return jobs


def process_alive(config_rel):
    r = _run(["pgrep", "-f", f"run_simulation.py.*{Path(config_rel).name}"])
    return bool(r) and r.returncode == 0 and bool(r.stdout.strip())


def slurm_node_ok():
    r = _run(["sinfo", "-h", "-o", "%T"])
    if not r or r.returncode != 0:
        return False
    states = [s.strip().rstrip("*~#") for s in r.stdout.split()]
    return any(s in USABLE_NODE_STATES for s in states)


def slurm_oldest_pending_age(name):
    """Seconds the run's pending Slurm job has waited (0 if unknown)."""
    r = _run(["squeue", "-h", "-n", name, "-o", "%V"])
    if not r or r.returncode != 0:
        return 0
    ages = []
    for ln in r.stdout.splitlines():
        try:
            ages.append(time.time() - time.mktime(time.strptime(ln.strip(), "%Y-%m-%dT%H:%M:%S")))
        except ValueError:
            pass
    return max(ages) if ages else 0


# ------------------------------------------------------------------ configs

def find_config(name):
    """config/<file>.yaml whose simulation.name == name (repo-relative), or None."""
    cfg_dir = REPO_ROOT / "config"
    direct = cfg_dir / f"{name}.yaml"
    candidates = [direct] + sorted(cfg_dir.glob("*.yaml"))
    for path in candidates:
        if not path.exists():
            continue
        data = run_log._load_yaml(path) or {}
        if (data.get("simulation") or {}).get("name") == name:
            return str(path.relative_to(REPO_ROOT))
    return None


def this_machine():
    """(name, remote_cfg) of the compute.remotes entry that is this machine, or None."""
    mine = push_outputs._local_addresses()
    for name, cfg in sorted(run_log.known_remotes().items()):
        if cfg["host"] in mine:
            return name, cfg
    return None


def session_for(config_rel):
    from config_utils import read_config
    return session_name_for(read_config(str(REPO_ROOT / config_rel)))


# ------------------------------------------------------------------- launch

def _launch_cmd(remote_cfg, session, config_rel, use_slurm):
    remote_dir = str(REPO_ROOT)
    q = shlex.quote
    if use_slurm:
        opts = remote_cfg.get("slurm") or {}
        parts = [f"{remote_dir}/scripts/remote/launch_slurm.sh", remote_cfg["conda_env"],
                 session, remote_dir, config_rel, opts.get("partition") or "-",
                 opts.get("mem", "512M"), opts.get("time", "60-00:00:00"), opts.get("cpus", 1)]
    else:
        parts = [f"{remote_dir}/scripts/remote/launch_tmux.sh", remote_cfg["conda_env"],
                 session, remote_dir, config_rel]
    return ["bash", "-lc", " ".join(q(str(p)) for p in parts)]


def relaunch(remote_cfg, session, config_rel, use_slurm):
    cmd = _launch_cmd(remote_cfg, session, config_rel, use_slurm)
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    for ln in (result.stdout + result.stderr).splitlines()[-4:]:
        log(f"    {ln}")
    return result.returncode == 0


# --------------------------------------------------------------------- main

def check_all(dry_run=False):
    me = this_machine()
    if me is None:
        raise SystemExit("watchdog: this machine is not in compute.remotes (run it on barbieri / the work computer)")
    machine, remote_cfg = me
    wants_slurm = str(remote_cfg.get("scheduler", "tmux")).lower() == "slurm"
    node_ok = slurm_node_ok() if wants_slurm else False
    names = watched_names()
    log(f"watchdog on {machine}: {len(names)} watched run(s)"
        + (f", Slurm node usable: {node_ok}" if wants_slurm else ""))
    for name in names:
        out_dir = OUTPUTS_DIR / name
        meta = run_log._load_yaml(out_dir / RUN_METADATA_FILENAME) or {}
        config_rel = watched_config(name) or find_config(name) or ""
        config_found = bool(config_rel) and (REPO_ROOT / config_rel).exists()
        session = session_for(config_rel) if config_found else name
        jobs = slurm_jobs(name) if wants_slurm else []
        running = (tmux_alive(session) or process_alive(config_rel or name)
                   or any(s in ("RUNNING", "COMPLETING", "CONFIGURING") for _, s in jobs))
        queued = [(j, s) for j, s in jobs if s not in ("RUNNING", "COMPLETING", "CONFIGURING")]
        action, reason = decide(
            outcome=meta.get("outcome"), running=running,
            slurm_states=[s for _, s in queued], node_ok=node_ok,
            queued_age_s=slurm_oldest_pending_age(name) if queued else 0,
            config_found=config_found,
            has_dump=(out_dir / "dump_data.json").exists(),
            has_bin=any(out_dir.glob("*.bin")) if out_dir.is_dir() else False,
            recent_restarts=recent_restarts(name),
        )
        suffix = f" ({reason})" if reason else ""
        if action == "done":
            log(f"  {name}: finished{suffix} -- no longer watched")
            if not dry_run:
                unwatch(name)
        elif action in ("running", "queued"):
            log(f"  {name}: {action}{suffix}")
        elif action == "skip":
            log(f"  {name}: NOT restarted{suffix}")
        else:
            use_slurm = wants_slurm and node_ok and action == "restart"
            how = "Slurm" if use_slurm else "tmux"
            log(f"  {name}: {action} -> relaunching via {how}{suffix}")
            if dry_run:
                continue
            if action == "restart_cancel_pending":
                for job_id, _ in queued:
                    log(f"    cancelling queued Slurm job {job_id}")
                    subprocess.run(["scancel", job_id])
            record_restart(name)
            ok = relaunch(remote_cfg, session, config_rel, use_slurm)
            log(f"  {name}: relaunch {'ok' if ok else 'FAILED'}")


def adopt_running():
    adopted = []
    if not OUTPUTS_DIR.is_dir():
        return adopted
    for d in sorted(OUTPUTS_DIR.iterdir()):
        meta = run_log._load_yaml(d / RUN_METADATA_FILENAME) or {}
        if not meta or meta.get("outcome") or marker_path(d.name).exists():
            continue
        config_rel = find_config(d.name)
        if not config_rel:
            continue
        alive = (tmux_alive(session_for(config_rel)) or process_alive(config_rel)
                 or bool(slurm_jobs(d.name)))
        if alive:
            watch(d.name, config_rel)
            adopted.append(d.name)
            log(f"  now watching {d.name}")
    if not adopted:
        log("  nothing running that is not already watched")
    return adopted


def stop(name):
    config_rel = watched_config(name) or find_config(name)
    unwatch(name)
    session = session_for(config_rel) if config_rel else name
    if tmux_alive(session):
        subprocess.run(["tmux", "kill-session", "-t", session])
        log(f"  killed tmux session {session}")
    for job_id, _ in slurm_jobs(name):
        subprocess.run(["scancel", job_id])
        log(f"  cancelled Slurm job {job_id}")
    log(f"  {name}: stopped and no longer watched")


def list_watched():
    me = this_machine()
    wants_slurm = bool(me) and str(me[1].get("scheduler", "tmux")).lower() == "slurm"
    for name in watched_names():
        config_rel = watched_config(name)
        meta = run_log._load_yaml(OUTPUTS_DIR / name / RUN_METADATA_FILENAME) or {}
        alive = bool(config_rel) and (tmux_alive(session_for(config_rel))
                                      or process_alive(config_rel)
                                      or (wants_slurm and bool(slurm_jobs(name))))
        state = f"finished ({meta['outcome']})" if meta.get("outcome") else ("running" if alive else "NOT RUNNING")
        print(f"{name}: {state}; restarts in 6 h: {recent_restarts(name)}")


def main(argv=None):
    p = argparse.ArgumentParser(description="Restart interrupted watched simulations.")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--list", action="store_true")
    p.add_argument("--adopt-running", action="store_true")
    p.add_argument("--watch", action="store_true", help="register a run (used by the launch scripts)")
    p.add_argument("--config", help="config file of the run to --watch")
    p.add_argument("--unwatch", metavar="RUN")
    p.add_argument("--stop", metavar="RUN")
    args = p.parse_args(argv)

    if args.watch:
        from config_utils import read_config
        config_path = Path(args.config).resolve()
        name = read_config(str(config_path))["simulation"]["name"]
        watch(name, str(config_path.relative_to(REPO_ROOT)))
        print(f"watchdog: now watching {name}")
    elif args.unwatch:
        unwatch(args.unwatch)
        print(f"watchdog: no longer watching {args.unwatch}")
    elif args.stop:
        stop(args.stop)
    elif args.adopt_running:
        adopt_running()
    elif args.list:
        list_watched()
    else:
        check_all(args.dry_run)


if __name__ == "__main__":
    main()

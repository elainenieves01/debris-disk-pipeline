"""Why was each body removed from the simulation?  Reconstructed by replay.

run_simulation.py removes a body for one of two reasons, but never saved which:
  escape   : rebound.Escape, body farther than exit_max_distance (1000 AU) from the origin
  unbound  : e > 1 or e < 0 at an output time
The archive only holds snapshots, so for every snapshot-to-snapshot drop in the body count we
reload the last snapshot that still had the body, repeat that one output step with the same rules,
and record which rule fires.  The replay is checked against the real next snapshot (same bodies
removed, same time); mismatches are flagged in the 'verified' column.

python removal_reasons.py            # all runs on the drive (slow, parallel) -> data/removal_reasons_1000TP.csv
python removal_reasons.py --test RUN # one run, prints as it goes
"""
import glob, os, sys, warnings
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
# archive folder (one sub-folder per run); on barbieri set RR_ARCHIVE_DIR=$HOME/debris-disk-pipeline/outputs
DRIVE = Path(os.environ.get("RR_ARCHIVE_DIR", "/Volumes/DebrisDiskDrive/archive_20Myr"))
NPROC = int(os.environ.get("RR_PROCS", 8))
CSV = HERE / "data" / "removal_reasons_1000TP.csv"
DMAX, DT = 1000.0, 1000.0
T_MAX = 2e7


def hashes(sim):
    return [sim.particles[k].name for k in range(sim.N)]


def replay(sim, target):
    """Repeat one loop iteration of run_simulation.py. Returns ({hash: (reason, e, r, role)}, sim)."""
    import rebound
    sim.exit_max_distance = DMAX
    out = {}

    def role(p):
        n = p.name
        return "TP" if n.startswith("TP_") else "MP" if n.startswith("MP_") else n

    try:
        sim.integrate(target)
    except rebound.Escape:
        idx = [i for i in range(1, sim.N)
               if np.sqrt(sim.particles[i].x ** 2 + sim.particles[i].y ** 2 + sim.particles[i].z ** 2) > DMAX]
        for i in reversed(idx):
            p = sim.particles[i]
            out[p.name] = ("escape (r > 1000 AU)", p.e, float(np.sqrt(p.x**2 + p.y**2 + p.z**2)), role(p), sim.t)
            sim.remove(i)
    idx = [i for i in range(1, sim.N) if sim.particles[i].e > 1.0 or sim.particles[i].e < 0.0]
    for i in reversed(idx):
        p = sim.particles[i]
        out[p.name] = ("unbound (e>1 or e<0)", p.e, float(np.sqrt(p.x**2 + p.y**2 + p.z**2)), role(p), sim.t)
        sim.remove(i)
    return out, sim


def do_run(args):
    import rebound
    run_dir, verbose = args
    run = os.path.basename(run_dir)
    rows = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sa = rebound.Simulationarchive(f"{run_dir}/{run}.bin")
        if sa.tmax < T_MAX - 1500:
            print(f"skip {run}: archive ends at {sa.tmax:.3g} yr", flush=True)
            return []
        prev = sa[0]
        prev_n = prev.N
        for i in range(1, len(sa)):
            if sa[i].t > T_MAX + 1500:
                break
            cur = sa[i]
            lost = set()
            if cur.N < prev_n:
                lost = set(hashes(prev)) - set(hashes(cur))
            if lost:
                t_prev = prev.t
                on_grid = abs(t_prev / DT - round(t_prev / DT)) < 1e-6
                target = (round(t_prev / DT) + 1) * DT if on_grid else (np.ceil(t_prev / DT) + 1) * DT
                # names of the lost bodies, from the earlier snapshot
                # (replay mutates `prev`, so take what we need first)
                res, rep = replay(prev, target)
                got = set(res)
                ok = (got == lost) and abs(rep.t - cur.t) < 1e-3
                for h in lost:
                    reason, e, r, role, t_rm = res.get(h, ("not reproduced", np.nan, np.nan, h[:2], np.nan))
                    rows.append((run, cur.t, h, role, reason, e, r, ok))
                if verbose:
                    print(f"t={cur.t:.4g} lost={len(lost)} replay={[(v[0][:6], round(v[1],3), round(v[2])) for v in res.values()]} ok={ok}", flush=True)
            prev, prev_n = cur, cur.N
    pd.DataFrame(rows, columns=COLS).to_csv(CSV.with_name(f"removal_reasons_{run}.csv"), index=False)
    print(f"done {run}: {len(rows)} removed bodies", flush=True)
    return rows


COLS = ["run", "snapshot_time_yr", "name", "role", "reason", "e_at_removal", "r_at_removal_AU", "verified"]

if __name__ == "__main__":
    if "--test" in sys.argv:
        run = sys.argv[sys.argv.index("--test") + 1]
        do_run((str(DRIVE / run), True))
    else:
        dirs = sorted(glob.glob(str(DRIVE / "SS_800MP_1000TP_10Myr_PSD2*_lorentzian")))
        with Pool(NPROC, maxtasksperchild=1) as pool:
            res = pool.map(do_run, [(d, False) for d in dirs], chunksize=1)
        pd.DataFrame([r for x in res for r in x], columns=COLS).to_csv(CSV, index=False)
        print("saved", CSV)

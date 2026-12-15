"""RMS e and RMS inc with NO Rayleigh cut (every body still in the simulation), for the
massive planetesimals and test particles of the 20 Myr 1000TP Lorentzian runs. Run on the
cluster; writes data/lorentzian_rms_curves_1000TP_20Myr{,_TP}_raw.csv in the same format as
fit_lorentzian_late_slopes.py, so the plotting scripts read them with --raw."""
import glob
import os
import sys
import warnings
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
T_MAX = 2e7
# --disk: only bodies with 85 <= a <= 130 AU at each snapshot (files get "_disk" instead of "_raw")
DISK = "--disk" in sys.argv


def read_run(run_dir):
    import rebound
    run = os.path.basename(run_dir)
    t, rows = [], []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sa = rebound.Simulationarchive(f"{run_dir}/{run}.bin")
        if sa.tmax < T_MAX - 1500:
            print(f"skip {run}: archive ends at {sa.tmax:.3g} yr", flush=True)
            return None
        for i in range(len(sa)):
            sim = sa[i]
            if sim.t > T_MAX + 1500:
                break
            n = sim.N
            xyz, vel, m = np.zeros((n, 3)), np.zeros((n, 3)), np.zeros(n)
            sim.serialize_particle_data(xyz=xyz, vxvyvz=vel, m=m)
            first = 2 if sim.particles[1].name == "GP" else 1  # skip star and planet
            r, v, mass = xyz[first:] - xyz[0], vel[first:] - vel[0], m[first:]
            h = np.cross(r, v)
            mu = sim.G * (m[0] + mass)
            ecc = np.linalg.norm(np.cross(v, h) / mu[:, None] - r / np.linalg.norm(r, axis=1)[:, None], axis=1)
            inc = np.degrees(np.arccos(np.clip(h[:, 2] / np.linalg.norm(h, axis=1), -1, 1)))
            disk = np.ones(len(ecc), bool)
            if DISK:
                a = 1.0 / (2.0 / np.linalg.norm(r, axis=1) - np.sum(v ** 2, axis=1) / mu)
                disk = (a >= 85.0) & (a <= 130.0)
            row = []
            for sel in ((mass > 0) & disk, (mass == 0) & disk):
                row += [np.sqrt(np.mean(ecc[sel] ** 2)), np.sqrt(np.mean(inc[sel] ** 2))]
            t.append(sim.t)
            rows.append(row)
    print(f"read {run}: last t = {t[-1]:.3g} yr", flush=True)
    return run, np.array(t), np.array(rows)


def main():
    from plot_all_rms_inc_overlay import clean
    dirs = sorted(glob.glob(str(HERE.parent / "outputs" / "SS_800MP_1000TP_10Myr_PSD2*_lorentzian")))
    with Pool(8, maxtasksperchild=1) as pool:
        results = [x for x in pool.map(read_run, dirs, chunksize=1) if x is not None]
    for k, tag in ((0, ""), (2, "_TP")):
        parts = []
        for run, t, rows in results:
            for j, name in enumerate(("rms_e", "rms_inc_deg")):
                tc, yc = clean(t, rows[:, k + j])
                parts.append(pd.DataFrame({"run": run, "quantity": name, "time_yr": tc, "value": yc}))
        out = HERE / "data" / f"lorentzian_rms_curves_1000TP_20Myr{tag}_{'disk' if DISK else 'raw'}.csv"
        pd.concat(parts).to_csv(out, index=False)
        print(f"saved {out}")


if __name__ == "__main__":
    main()

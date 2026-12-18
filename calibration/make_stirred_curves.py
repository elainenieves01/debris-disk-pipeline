"""RMS e and RMS inc of subsets of the bodies, chosen by the outcome the stirring analysis of
StirringLevelsCode/getDebrisStirringLevelInReboundSim_rb5_particles.py gives each body at 20 Myr:
  "stirred"      only the stirred bodies (scattered and unstirred left out at every snapshot)
  "unscattered"  stirred + unstirred bodies (only the scattered ones left out)
for the massive planetesimals and the test particles of each 20 Myr 1000TP Lorentzian run.
Run where the archives are (barbieri).

    python make_stirred_curves.py RUN [RUN ...]    # one part file per run in data/stirred_parts/
    python make_stirred_curves.py --merge          # merge them into
        data/lorentzian_rms_curves_1000TP_20Myr{,_TP}_{stirred,unscattered}.csv   (same format as the _raw/_disk files)

Stirred and unstirred bodies are still in the simulation at the last snapshot (a body missing there counts as
scattered), so every one of them exists at every snapshot. Quantities are measured relative to the star, as in
make_raw_curves.py. No Rayleigh cut and no a-range cut are applied on top.
"""
import glob
import sys
import warnings
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUTS = HERE.parent / "outputs"
PARTS = HERE / "data" / "stirred_parts"
OUTCOMES = HERE.parent / "StirringLevelsCode" / "outputs_particles" / "data"
T_MAX = 2e7


def read_run(run):
    import rebound
    from plot_all_rms_inc_overlay import clean
    out = pd.read_csv(OUTCOMES / f"stirringParticleOutcomes_{run}.csv")
    subsets = {"stirred": set(out.loc[out["outcome"] == "Stirred", "name"].astype(str)),
               "unscattered": set(out.loc[out["outcome"] != "Scattered", "name"].astype(str))}
    sa = rebound.Simulationarchive(str(OUTS / run / f"{run}.bin"))
    t, rows, names, last_n = [], [], None, -1
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for i in range(len(sa)):
            sim = sa[i]
            if sim.t > T_MAX + 1500:
                break
            n = sim.N
            if n != last_n:  # removal keeps the order, so names only change when N changes
                names = np.array([sim.particles[j].name or "" for j in range(n)])
                keep = {k: np.isin(names, list(v)) for k, v in subsets.items()}
                last_n = n
            xyz, vel, m = np.zeros((n, 3)), np.zeros((n, 3)), np.zeros(n)
            sim.serialize_particle_data(xyz=xyz, vxvyvz=vel, m=m)
            r, v = xyz[1:] - xyz[0], vel[1:] - vel[0]
            mass, sel0 = m[1:], {k: x[1:] for k, x in keep.items()}
            if sim.particles[1].name == "GP":
                r, v, mass, sel0 = r[1:], v[1:], mass[1:], {k: x[1:] for k, x in sel0.items()}
            h = np.cross(r, v)
            mu = sim.G * (m[0] + mass)
            ecc = np.linalg.norm(np.cross(v, h) / mu[:, None] - r / np.linalg.norm(r, axis=1)[:, None], axis=1)
            inc = np.degrees(np.arccos(np.clip(h[:, 2] / np.linalg.norm(h, axis=1), -1, 1)))
            row = []
            for name in subsets:
                for sel in (sel0[name] & (mass > 0), sel0[name] & (mass == 0)):
                    row += [np.sqrt(np.mean(ecc[sel] ** 2)) if sel.any() else np.nan,
                            np.sqrt(np.mean(inc[sel] ** 2)) if sel.any() else np.nan, int(sel.sum())]
            t.append(sim.t)
            rows.append(row)
    rows = np.array(rows)
    last = rows[-1]
    if t[-1] < T_MAX - 1500:
        print(f"skip {run}: ends at {t[-1]:.3g}", flush=True)
        return
    # every stirred body must be there at the end (else the classification and the archive disagree)
    parts = []
    for si, (sub, members) in enumerate(subsets.items()):
        assert int(last[6 * si + 2]) + int(last[6 * si + 5]) == len(members), (run, sub, last, len(members))
        for k, role in ((0, "MP"), (3, "TP")):
            for j, name in enumerate(("rms_e", "rms_inc_deg")):
                tc, yc = clean(np.array(t), rows[:, 6 * si + k + j])
                parts.append(pd.DataFrame({"run": run, "subset": sub, "role": role, "quantity": name,
                                           "time_yr": tc, "value": yc}))
    PARTS.mkdir(parents=True, exist_ok=True)
    pd.concat(parts).to_csv(PARTS / f"{run}.csv", index=False)
    print(f"{run}: " + ", ".join(f"{len(v)} {k}" for k, v in subsets.items()), flush=True)


def merge():
    df = pd.concat(pd.read_csv(f) for f in sorted(glob.glob(str(PARTS / "*.csv"))))
    for sub in ("stirred", "unscattered"):
        for role, tag in (("MP", ""), ("TP", "_TP")):
            d = df[(df["role"] == role) & (df["subset"] == sub)].drop(columns=["role", "subset"])
            d.to_csv(HERE / "data" / f"lorentzian_rms_curves_1000TP_20Myr{tag}_{sub}.csv", index=False)
            print(sub, tag or "MP", d["run"].nunique(), "runs")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--merge" in sys.argv:
        merge()
    else:
        with Pool(min(6, len(args)), maxtasksperchild=1) as pool:
            pool.map(read_run, args, chunksize=1)

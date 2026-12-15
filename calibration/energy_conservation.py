"""Relative energy error |(E-E0)/E0| per snapshot for every 1000TP lorentzian run.
Step 1 (slow, cached): read every snapshot -> data/energy_conservation_1000TP.csv
Step 2: plot (python energy_conservation.py --plot)."""
import glob, os, sys, warnings
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
CSV = HERE / "data" / "energy_conservation_1000TP.csv"
T_MAX = 2e7  # reads archives on the external drive (22 finished runs)


def read_run(run_dir):
    import rebound
    run = os.path.basename(run_dir)
    out = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sa = rebound.Simulationarchive(f"{run_dir}/{run}.bin")
        E0 = None
        for i in range(len(sa)):
            sim = sa[i]
            if sim.t > T_MAX + 1500:
                break
            E = sim.energy()
            if E0 is None:
                E0 = E
            out.append((run, sim.t, sim.N, E, abs((E - E0) / E0)))
    print(f"read {run}: {len(out)} snapshots, last t = {out[-1][1]:.3g}", flush=True)
    return out


def main():
    dirs = sorted(glob.glob(str(Path("/Volumes/DebrisDiskDrive/archive_20Myr") / "SS_800MP_1000TP_10Myr_PSD2*_lorentzian")))
    with Pool(8, maxtasksperchild=1) as pool:
        res = pool.map(read_run, dirs, chunksize=1)
    df = pd.DataFrame([r for x in res for r in x], columns=["run", "time_yr", "N", "E", "dE_rel"])
    df.to_csv(CSV, index=False)
    print("saved", CSV)


if __name__ == "__main__":
    main()


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    df = pd.read_csv(CSV); df = df[df.time_yr > 0]  # t=0 snapshot has dE=0 by construction
    masses = ["none", "1Mearth", "10Mearth", "25Mearth", "50Mearth", "100Mearth", "500Mearth", "1Mjup"]
    cols = plt.cm.viridis(np.linspace(0, 0.95, len(masses)))
    fig, axes = plt.subplots(2, 3, figsize=(18, 9), sharex=True, sharey="row")
    for j, q in enumerate("ABC"):
        for m, c in zip(masses, cols):
            d = df[df.run == f"SS_800MP_1000TP_10Myr_PSD2{q}_{m}_lorentzian"]
            if d.empty:
                continue
            axes[0, j].loglog(d.time_yr.clip(lower=1), d.dE_rel.clip(lower=1e-17), color=c, lw=0.8, label=m)
            axes[1, j].semilogx(d.time_yr.clip(lower=1), d.N, color=c, lw=0.8)
        axes[0, j].set_title(f"PSD2{q}")
        axes[1, j].set_xlabel("time (yr)")
    axes[0, 0].set_ylabel("|(E - E0)/E0|")
    axes[1, 0].set_ylabel("N bodies in simulation")
    axes[0, 0].legend(title="planet", fontsize=8)
    fig.suptitle("Energy conservation per snapshot (jumps coincide with bodies removed from the simulation)")
    fig.tight_layout()
    out = HERE / "energy_conservation_1000TP_20Myr.png"
    fig.savefig(out, dpi=130)
    print("saved", out)


if "--plot" in sys.argv:
    plot()

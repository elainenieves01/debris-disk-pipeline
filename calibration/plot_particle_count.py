"""Number of massive planetesimals and test particles in every snapshot of the 1000TP
Lorentzian runs (bodies are only ever removed: escaped past 1000 AU or unbound).
  --read  on the cluster: writes data/particle_counts_1000TP.csv
  (none)  draws particle_count_1000TP.png from that CSV."""
import glob
import os
import sys
import warnings
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV = HERE / "data" / "particle_counts_1000TP.csv"
OUT = HERE / "particle_count_1000TP.png"


def read_run(run_dir):
    import rebound
    run = os.path.basename(run_dir)
    rows = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sa = rebound.Simulationarchive(f"{run_dir}/{run}.bin")
        for i in range(len(sa)):
            try:
                sim = sa[i]
            except Exception:  # snapshot still being written in a running archive
                break
            names = [sim.particles[k].name or "" for k in range(1, sim.N)]
            rows.append((run, sim.t, sum(n.startswith("MP_") for n in names),
                         sum(n.startswith("TP_") for n in names)))
    print(f"read {run}: {len(rows)} snapshots, last t = {rows[-1][1]:.3g} yr", flush=True)
    return rows


def read():
    import pandas as pd
    dirs = sorted(glob.glob(str(HERE.parent / "outputs" / "SS_800MP_1000TP_10Myr_PSD2*_lorentzian")))
    with Pool(8, maxtasksperchild=1) as pool:
        rows = [r for part in pool.map(read_run, dirs, chunksize=1) for r in part]
    CSV.parent.mkdir(exist_ok=True)
    pd.DataFrame(rows, columns=["run", "time_yr", "n_mp", "n_tp"]).to_csv(CSV, index=False)
    print(f"saved {CSV} ({len(rows)} rows)")


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import pandas as pd

    planets = {"none": ("no planet", "0.6"), "1Mearth": ("1 M$_\\oplus$", "#440154"),
               "10Mearth": ("10 M$_\\oplus$", "#443983"), "25Mearth": ("25 M$_\\oplus$", "#31688e"),
               "50Mearth": ("50 M$_\\oplus$", "#21918c"), "100Mearth": ("100 M$_\\oplus$", "#35b779"),
               "1Mjup": ("1 M$_{Jup}$ (318 M$_\\oplus$)", "#e6a100"), "500Mearth": ("500 M$_\\oplus$", "#d6336c")}
    psds = {"PSD2A": 2.5, "PSD2B": 3.5, "PSD2C": 4.2}
    df = pd.read_csv(CSV)
    df["psd"] = df.run.str.extract(r"(PSD2[ABC])")
    df["planet"] = df.run.str.extract(r"PSD2[ABC]_(\w+)_lorentzian")
    fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharex=True, sharey="row")
    for c, (psd, q) in enumerate(psds.items()):
        for r, (col, lab) in enumerate((("n_mp", "massive planetesimals"), ("n_tp", "test particles"))):
            ax = axes[r, c]
            for planet, (tex, colour) in planets.items():
                d = df[(df.psd == psd) & (df.planet == planet)]
                if d.empty:
                    continue
                short = "" if d.time_yr.max() >= 1.999e7 else "  (shorter run)"
                ax.plot(d.time_yr / 1e6, d[col], color=colour, lw=1.4, label=tex)
                if short:
                    ax.plot(d.time_yr.iloc[-1] / 1e6, d[col].iloc[-1], "x", color=colour, ms=8)
            ax.set_title(f"{lab}, q = {q}")
            ax.grid(alpha=0.2)
            if c == 0:
                ax.set_ylabel("number remaining")
            if r == 1:
                ax.set_xlabel("time (Myr)")
    handles = {l: h for ax in axes.flat for h, l in zip(*ax.get_legend_handles_labels())}
    order = [t for t, _ in planets.values() if t in handles]
    fig.legend([handles[t] for t in order], order, loc="upper center", ncol=8, frameon=False, bbox_to_anchor=(0.5, 0.955))
    fig.suptitle("Number of particles in each snapshot (x = run has not reached 20 Myr)")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(OUT, dpi=130)
    print(f"saved {OUT}")


if __name__ == "__main__":
    read() if "--read" in sys.argv else plot()

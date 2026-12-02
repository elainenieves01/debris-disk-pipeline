"""
plot_a_histogram.py

Histogram of the semimajor axes a of the massive planetesimals (MPs) and the test
particles (TPs) of the 1000TP Lorentzian PSD2 runs at t = 10 Myr, with the initial
distribution for comparison. Runs are pooled by planet-mass group and each histogram is
normalised to the fraction of that group's bodies, so groups with different numbers of
runs (and bodies removed during a run) are comparable.

Two steps, because the archives live on the cluster:

    # on the cluster: read a, e of every body at its initial snapshot and at t = 1e7 yr
    python plot_a_histogram.py --read
    # anywhere with the CSV: draw the figure
    python plot_a_histogram.py

Via the laptop:
    python src/launch/remote_plot.py calibration/plot_a_histogram.py --read     # reads + fetches CSV
    python calibration/plot_a_histogram.py                                      # plots locally

The snapshot nearest 1e7 yr is used, so runs already being extended past 10 Myr are
treated as they were at 10 Myr. Bodies removed during a run (ejected or lost) are not in
the final histogram; only bound orbits (a > 0, e < 1) are counted.

Writes: calibration/data/final_a_10Myr_1000TP.csv (--read), calibration/a_histogram_10Myr_1000TP.png
"""

import glob
import os
import sys
import warnings
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CSV = Path(__file__).resolve().parent / "data" / "final_a_10Myr_1000TP.csv"
OUT = Path(__file__).resolve().parent / "a_histogram_10Myr_1000TP.png"
T_FINAL = 1e7

GROUPS = [("none", ("none",), "no planet", "#2a78d6"),
          ("small", ("1Mearth", "10Mearth", "25Mearth"), "1-25 M$_\\oplus$ planet", "#2f9e6b"),
          ("mid", ("50Mearth", "100Mearth"), "50-100 M$_\\oplus$ planet", "#eb6834"),
          ("big", ("500Mearth", "1Mjup"), "500 M$_\\oplus$ - 1 M$_{Jup}$ planet", "#9b2d9b")]
ROLES = [("massive_planetesimal", "Massive planetesimals"), ("test_particle", "Test particles")]


def read_archives():
    import numpy as np
    import pandas as pd
    import rebound
    sys.path[:0] = [str(REPO_ROOT / "src" / s) for s in ("plotting", "utilities", "config_io")]
    from summary_figures import _role_for_name

    rows = []
    for d in sorted(glob.glob(str(REPO_ROOT / "outputs" / "SS_800MP_1000TP_10Myr_PSD2*_lorentzian"))):
        run = os.path.basename(d)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            sa = rebound.Simulationarchive(f"{d}/{run}.bin")
            snaps = {"initial": sa[0], "final": sa.getSimulation(T_FINAL, mode="close")}
        if abs(snaps["final"].t - T_FINAL) > 1500:
            print(f"{run}: no snapshot near 1e7 yr (got {snaps['final'].t}); skipped")
            continue
        for stage, sim in snaps.items():
            for k in range(1, sim.N):
                p = sim.particles[k]
                role = _role_for_name(p.name or "")
                if role in dict(ROLES):
                    o = p.orbit(primary=sim.particles[0])
                    rows.append((run, run.split("_")[5], role, stage, o.a, o.e))
        print(f"read {run}", flush=True)
    CSV.parent.mkdir(exist_ok=True)
    df = pd.DataFrame(rows, columns=["run", "planet", "role", "stage", "a_AU", "e"])
    df.to_csv(CSV, index=False)
    print(f"saved {CSV} ({len(df)} rows)")


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    df = pd.read_csv(CSV)
    df = df[(df["a_AU"] > 0) & (df["e"] < 1)]
    zoom = np.arange(90, 112.01, 0.25)
    wide = np.arange(90, 560.01, 5.0)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for col, (role, title) in enumerate(ROLES):
        sub = df[df["role"] == role]
        ax_z, ax_w = axes[0, col], axes[1, col]

        # initial disk: pooled over all runs, normalised like the final histograms
        init_all = sub[sub["stage"] == "initial"]["a_AU"].to_numpy()
        w0 = np.full(len(init_all), 1 / len(init_all))
        ax_z.hist(init_all, bins=zoom, weights=w0, color="0.82", label="initial (all runs)")
        for ax, bins in ((ax_z, zoom), (ax_w, wide)):
            for _, planets, label, colour in GROUPS:
                a = sub[(sub["stage"] == "final") & sub["planet"].isin(planets)]["a_AU"].to_numpy()
                n_runs = sub[sub["planet"].isin(planets)]["run"].nunique()
                counts, _ = np.histogram(a, bins=bins)
                frac = counts / len(a)
                centres = 0.5 * (bins[:-1] + bins[1:])
                lab = f"{label} (final; {n_runs} runs, {len(a)} bodies)" if ax is ax_z else None
                if ax is ax_z:
                    ax.step(centres, frac, where="mid", color=colour, linewidth=1.5, label=lab)
                else:
                    nz = counts > 0
                    ax.plot(centres[nz], frac[nz], "o", color=colour, markersize=4, alpha=0.85)
        ax_z.set_title(f"{title}: a at 10 Myr")
        ax_z.set_xlabel("Semimajor axis a (AU)")
        ax_z.set_ylabel("Fraction of bodies per 0.25 AU bin")
        ax_z.set_xlim(90, 112)
        ax_w.set_yscale("log")
        ax_w.set_xlim(90, 560)
        ax_w.axvline(250, color="0.5", linestyle=":", linewidth=1)
        ax_w.set_xlabel("Semimajor axis a (AU)")
        ax_w.set_ylabel("Fraction of bodies per 5 AU bin (log; empty bins omitted)")
        ax_w.set_title("Full range, tail (dotted line: 250 AU)")
        for ax in (ax_z, ax_w):
            ax.grid(alpha=0.25, linewidth=0.6, which="both")
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
        ax_z.legend(fontsize=8, frameon=False, loc="upper right")
    fig.suptitle("Semimajor-axis distribution, 1000TP Lorentzian PSD2 runs (24 runs) at t = 10 Myr")
    fig.tight_layout()
    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved {OUT}")


if __name__ == "__main__":
    read_archives() if "--read" in sys.argv else plot()

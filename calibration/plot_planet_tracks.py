"""
plot_planet_tracks.py

Path of the giant planet in every 1000TP Lorentzian PSD2 run with a planet: its position
(x, y, z relative to the star) and orbit (a, e, inc) at the archive snapshots.

Snapshots are every 1000 yr, longer than the planet's orbital period (~600-850 yr at
68-90 AU), so consecutive points jump around the orbit rather than draw it; the x-y figure
colours each point by time, which shows whether the orbit drifts, widens or turns. The a(t)
and e(t) figure shows the migration itself.

Two steps, because the archives live on the cluster:

    python plot_planet_tracks.py --read     # on the cluster: writes the CSV
    python plot_planet_tracks.py            # anywhere with the CSV: draws the figures

Via the laptop:
    python src/launch/remote_plot.py --detach --session tracks calibration/plot_planet_tracks.py --read
    python src/launch/remote_plot.py --fetch-only && python calibration/plot_planet_tracks.py

Every snapshot up to 1e5 yr (the first 100) is read, then every STRIDE-th one, up to the end of each archive
(runs still running are read as far as they have got).

Writes: calibration/data/planet_tracks_1000TP.csv (--read),
        calibration/planet_tracks_xy_1000TP.png, calibration/planet_tracks_ae_1000TP.png
"""

import glob
import os
import sys
import warnings
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
CSV = HERE / "data" / "planet_tracks_1000TP.csv"
OUT_XY = HERE / "planet_tracks_xy_1000TP.png"
OUT_AE = HERE / "planet_tracks_ae_1000TP.png"
STRIDE = 5
WORKERS = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 6

PLANET_ORDER = ["1Mearth", "10Mearth", "25Mearth", "50Mearth", "100Mearth", "500Mearth", "1Mjup"]
PLANET_TEX = {"1Mearth": "1 M$_\\oplus$", "10Mearth": "10 M$_\\oplus$", "25Mearth": "25 M$_\\oplus$",
              "50Mearth": "50 M$_\\oplus$", "100Mearth": "100 M$_\\oplus$",
              "500Mearth": "500 M$_\\oplus$", "1Mjup": "1 M$_{Jup}$"}
PSD_Q = {"PSD2A": 2.5, "PSD2B": 3.5, "PSD2C": 4.2}
PSD_COLOURS = {"PSD2A": "#2a78d6", "PSD2B": "#eb6834", "PSD2C": "#2f9e6b"}


def read_run(run_dir):
    import rebound
    run = os.path.basename(run_dir)
    rows = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sa = rebound.Simulationarchive(f"{run_dir}/{run}.bin")
        n = len(sa)
        # snapshots are 1000 yr apart, so the first 100 cover t <= 1e5 yr: read all of those
        for i in range(n):
            if i > 100 and i % STRIDE and i != n - 1:
                continue
            try:
                sim = sa[i]
            except Exception:  # a snapshot still being written at the end of a running archive
                break
            star = sim.particles[0]
            gp = next((p for p in sim.particles[1:] if p.name == "GP"), None)
            if gp is None:
                continue
            o = gp.orbit(primary=star)
            rows.append((run, sim.t, gp.x - star.x, gp.y - star.y, gp.z - star.z, o.a, o.e,
                         o.inc * 57.29577951308232))
    print(f"read {run}: {len(rows)} snapshots, last t = {rows[-1][1]:.4g} yr", flush=True)
    return rows


def read_archives():
    from multiprocessing import Pool
    import pandas as pd
    dirs = [d for d in sorted(glob.glob(str(REPO_ROOT / "outputs" / "SS_800MP_1000TP_10Myr_PSD2*_lorentzian")))
            if os.path.basename(d).split("_")[5] != "none"]
    with Pool(min(WORKERS, len(dirs)), maxtasksperchild=1) as pool:
        rows = [r for rs in pool.map(read_run, dirs, chunksize=1) for r in rs]
    CSV.parent.mkdir(exist_ok=True)
    df = pd.DataFrame(rows, columns=["run", "time_yr", "x_AU", "y_AU", "z_AU", "a_AU", "e", "inc_deg"])
    df.to_csv(CSV, index=False)
    print(f"saved {CSV} ({len(df)} rows)")


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LogNorm
    import numpy as np
    import pandas as pd

    df = pd.read_csv(CSV)
    df["psd"] = df["run"].str.split("_").str[4]
    df["planet"] = df["run"].str.split("_").str[5]
    df = df[df["time_yr"] > 0]  # log colour scale

    # --- x-y track, coloured by time ---
    norm = LogNorm(vmin=df["time_yr"].min(), vmax=df["time_yr"].max())
    fig, axes = plt.subplots(len(PLANET_ORDER), 3, figsize=(10.5, 3.4 * len(PLANET_ORDER)))
    for row, planet in enumerate(PLANET_ORDER):
        for col, psd in enumerate(PSD_Q):
            ax = axes[row, col]
            g = df[(df["planet"] == planet) & (df["psd"] == psd)].sort_values("time_yr")
            if row == 0:
                ax.set_title(f"q = {PSD_Q[psd]} ({psd})")
            if col == 0:
                ax.set_ylabel(f"{PLANET_TEX[planet]} planet\ny (AU)")
            ax.set_aspect("equal")
            if g.empty:
                ax.text(0.5, 0.5, "no data", transform=ax.transAxes, ha="center", va="center", color="0.5")
                continue
            sc = ax.scatter(g["x_AU"], g["y_AU"], c=g["time_yr"], s=1.5, cmap="viridis", norm=norm,
                            linewidths=0, rasterized=True)
            ax.plot(0, 0, "*", color="gold", markeredgecolor="k", markersize=8)
            first, last = g.iloc[0], g.iloc[-1]
            ax.plot(first["x_AU"], first["y_AU"], "o", mfc="none", mec="k", ms=6)
            ax.plot(last["x_AU"], last["y_AU"], "s", color="crimson", ms=5)
            lim = 1.1 * np.hypot(g["x_AU"], g["y_AU"]).max()
            ax.set_xlim(-lim, lim)
            ax.set_ylim(-lim, lim)
            ax.text(0.02, 0.02, f"a: {first['a_AU']:.1f} $\\rightarrow$ {last['a_AU']:.1f} AU\n"
                                f"e: {first['e']:.3f} $\\rightarrow$ {last['e']:.3f}\n"
                                f"to t = {last['time_yr'] / 1e6:.1f} Myr",
                    transform=ax.transAxes, fontsize=6.5, color="0.2")
            ax.grid(alpha=0.2, linewidth=0.5)
    for ax in axes[-1]:
        ax.set_xlabel("x (AU)")
    fig.tight_layout(rect=(0, 0, 0.92, 0.985))
    cax = fig.add_axes((0.93, 0.3, 0.015, 0.4))
    fig.colorbar(sc, cax=cax, label="time (yr)")
    fig.suptitle("Giant-planet position at each snapshot (colour = time; open circle = start, red square = end)")
    fig.savefig(OUT_XY, dpi=170, bbox_inches="tight")
    plt.close(fig)
    print(f"saved {OUT_XY}")

    # --- a(t), e(t), inc(t): one row per planet mass, the three slopes overlaid ---
    fig, axes = plt.subplots(len(PLANET_ORDER), 3, figsize=(14, 2.4 * len(PLANET_ORDER)), sharex=True)
    for row, planet in enumerate(PLANET_ORDER):
        for psd in PSD_Q:
            g = df[(df["planet"] == planet) & (df["psd"] == psd)].sort_values("time_yr")
            if g.empty:
                continue
            for ax, col in zip(axes[row], ("a_AU", "e", "inc_deg")):
                ax.plot(g["time_yr"], g[col], color=PSD_COLOURS[psd], linewidth=1,
                        label=f"q = {PSD_Q[psd]} ({psd})")
        axes[row, 0].set_ylabel(f"{PLANET_TEX[planet]} planet\na (AU)")
        axes[row, 1].set_ylabel("e")
        axes[row, 2].set_ylabel("inclination (deg)")
        for ax in axes[row]:
            ax.set_xscale("log")
            ax.grid(alpha=0.25, linewidth=0.6, which="both")
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
    axes[0, 0].set_title("Semimajor axis")
    axes[0, 1].set_title("Eccentricity")
    axes[0, 2].set_title("Inclination")
    for ax in axes[-1]:
        ax.set_xlabel("Time (yr)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.0))
    fig.suptitle("Giant-planet orbit vs time", y=1.02)
    fig.tight_layout(rect=(0, 0, 1, 0.985))
    fig.savefig(OUT_AE, dpi=170, bbox_inches="tight")
    plt.close(fig)
    print(f"saved {OUT_AE}")


if __name__ == "__main__":
    read_archives() if "--read" in sys.argv else plot()

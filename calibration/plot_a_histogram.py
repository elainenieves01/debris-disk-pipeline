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
    python plot_a_histogram.py --per-run   # one panel per run (ring + full-range figures)
    python plot_a_histogram.py --xy        # face-on x-y positions, one panel per run
    python plot_a_histogram.py --xz        # edge-on x-z positions, one panel per run
    # add --tmax 2e7 to both steps for the 20 Myr record (runs not yet at 20 Myr are skipped)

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
T_FINAL = float(sys.argv[sys.argv.index("--tmax") + 1]) if "--tmax" in sys.argv else 1e7
T_TAG = f"{T_FINAL / 1e6:.0f}Myr"
CSV = Path(__file__).resolve().parent / "data" / f"final_a_{T_TAG}_1000TP.csv"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import disk_filter  # noqa: E402

OUT = Path(__file__).resolve().parent / f"a_histogram_{T_TAG}_1000TP{disk_filter.TAG}.png"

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
            if sa.tmax < T_FINAL - 1500:
                print(f"{run}: archive ends at {sa.tmax:.3g} yr, before {T_FINAL:.0e}; skipped")
                continue
            snaps = {"initial": sa[0], "final": sa.getSimulation(T_FINAL, mode="close")}
        if abs(snaps["final"].t - T_FINAL) > 1500:
            print(f"{run}: no snapshot near {T_FINAL:.0e} yr (got {snaps['final'].t}); skipped")
            continue
        for stage, sim in snaps.items():
            star = sim.particles[0]
            for k in range(1, sim.N):
                p = sim.particles[k]
                role = _role_for_name(p.name or "")
                if role in dict(ROLES) or role == "giant_planet":
                    o = p.orbit(primary=star)
                    rows.append((run, run.split("_")[5], role, stage, o.a, o.e,
                                 p.x - star.x, p.y - star.y, p.z - star.z))
        print(f"read {run}", flush=True)
    CSV.parent.mkdir(exist_ok=True)
    df = pd.DataFrame(rows, columns=["run", "planet", "role", "stage", "a_AU", "e", "x_AU", "y_AU", "z_AU"])
    df.to_csv(CSV, index=False)
    print(f"saved {CSV} ({len(df)} rows)")


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    df = disk_filter.apply(pd.read_csv(CSV))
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
        ax_z.set_title(f"{title}: a at {T_FINAL / 1e6:.0f} Myr")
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
    fig.suptitle(f"Semimajor-axis distribution, 1000TP Lorentzian PSD2 runs ({df['run'].nunique()} runs) at t = {T_FINAL / 1e6:.0f} Myr" + disk_filter.NOTE)
    fig.tight_layout()
    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved {OUT}")


PLANET_ORDER = ["none", "1Mearth", "10Mearth", "25Mearth", "50Mearth", "100Mearth", "500Mearth", "1Mjup"]
PLANET_TEX = {"none": "no planet", "1Mearth": "1 M$_\\oplus$", "10Mearth": "10 M$_\\oplus$",
              "25Mearth": "25 M$_\\oplus$", "50Mearth": "50 M$_\\oplus$", "100Mearth": "100 M$_\\oplus$",
              "500Mearth": "500 M$_\\oplus$", "1Mjup": "1 M$_{Jup}$"}
PSD_Q = {"PSD2A": 2.5, "PSD2B": 3.5, "PSD2C": 4.2}
ROLE_COLOURS = {"massive_planetesimal": "#2a78d6", "test_particle": "#eb6834"}


def plot_per_run():
    """One panel per run (rows: planet mass, columns: q), raw final a of MPs and TPs.

    Two figures: the ring (85-115 AU, linear) and the full range from 50 AU (log, 5 AU bins).
    Each body type is normalised to its own number of bodies in that run.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    df = disk_filter.apply(pd.read_csv(CSV))
    df = df[(df["a_AU"] > 0) & (df["e"] < 1)]
    df["psd"] = df["run"].str.split("_").str[4]
    a_max = df[df["stage"] == "final"]["a_AU"].max()
    views = (("ring", np.arange(85, 115.01, 0.5), False, (85, 115), "0.5 AU"),
             ("full", np.arange(50, 5 * np.ceil(a_max / 5) + 0.01, 5.0), True, (50, 5 * np.ceil(a_max / 5)), "5 AU"))
    for view, bins, logy, xlim, width in views:
        fig, axes = plt.subplots(len(PLANET_ORDER), 3, figsize=(13, 2.0 * len(PLANET_ORDER)),
                                 sharex=True, sharey=True)
        for row, planet in enumerate(PLANET_ORDER):
            for col, psd in enumerate(PSD_Q):
                ax = axes[row, col]
                run_df = df[(df["planet"] == planet) & (df["psd"] == psd)]
                if row == 0:
                    ax.set_title(f"q = {PSD_Q[psd]} ({psd})")
                if col == 0:
                    ax.set_ylabel(PLANET_TEX[planet] + ("" if planet == "none" else " planet"))
                if run_df.empty:
                    ax.text(0.5, 0.5, f"not at {T_FINAL / 1e6:.0f} Myr yet", transform=ax.transAxes,
                            ha="center", va="center", color="0.5", fontsize=9)
                    continue
                init = run_df[(run_df["stage"] == "initial") & run_df["role"].isin(dict(ROLES))]["a_AU"].to_numpy()
                ax.hist(init, bins=bins, weights=np.full(len(init), 1 / len(init)), color="0.85",
                        label="initial (MPs + TPs)")
                notes = []
                for role, lab in ROLES:
                    a = run_df[(run_df["stage"] == "final") & (run_df["role"] == role)]["a_AU"].to_numpy()
                    counts, _ = np.histogram(a, bins=bins)
                    ax.step(0.5 * (bins[:-1] + bins[1:]), counts / max(len(a), 1), where="mid",
                            color=ROLE_COLOURS[role], linewidth=1.2, label=lab)
                    short = "MP" if role == "massive_planetesimal" else "TP"
                    notes.append(f"{short}: N={len(a)}, med {np.median(a):.1f}, <85 AU: {(a < 85).sum()}, >200 AU: {(a > 200).sum()}")
                ax.text(0.99, 0.97, "\n".join(notes), transform=ax.transAxes, ha="right", va="top",
                        fontsize=6.5, color="0.25")
                if logy:
                    ax.set_yscale("log")
                ax.set_xlim(*xlim)
                ax.grid(alpha=0.25, linewidth=0.6, which="both")
                for side in ("top", "right"):
                    ax.spines[side].set_visible(False)
        for ax in axes[-1]:
            ax.set_xlabel("Semimajor axis a (AU)")
        handles, labels = next(ax for ax in axes.flat if ax.get_legend_handles_labels()[0]).get_legend_handles_labels()
        fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.0))
        fig.suptitle(f"Raw semimajor axes (no Rayleigh cut) at t = {T_FINAL / 1e6:.0f} Myr, each run; "
                     f"fraction of that body type per {width} bin" + (" (log)" if logy else "") + disk_filter.NOTE, y=1.02)
        fig.supylabel("Planet mass (rows)")
        fig.tight_layout(rect=(0, 0, 1, 0.985))
        out = OUT.with_name(OUT.stem + f"_per_run_{view}.png")
        fig.savefig(out, dpi=170, bbox_inches="tight")
        plt.close(fig)
        print(f"saved {out}")


def plot_xy(edge_on=False):
    """Positions at the final snapshot, one panel per run (same grid as --per-run).

    Face-on (x-y, equal axes) or, with edge_on, edge-on (x-z; z is stretched, since the
    disk is only a few AU thick). For each, two views -- the ring and the full extent of
    every body -- and three body sets: both types together, massive planetesimals only,
    test particles only. Positions are relative to the star; raw (no Rayleigh cut);
    planet marked if present.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    df = disk_filter.apply(pd.read_csv(CSV))
    if "x_AU" not in df:
        raise SystemExit(f"{CSV} has no positions; rerun with --read")
    df = df[df["stage"] == "final"].copy()
    df["psd"] = df["run"].str.split("_").str[4]
    bodies = df[df["role"].isin(dict(ROLES))]
    vert = "z_AU" if edge_on else "y_AU"
    vname = "z" if edge_on else "y"
    r_max = (bodies["x_AU"].abs().max() if edge_on else np.hypot(bodies["x_AU"], bodies["y_AU"]).max())
    full = 50 * np.ceil(r_max / 50)
    if edge_on:
        z_full = 10 * np.ceil(bodies["z_AU"].abs().max() / 10)
        views = (("ring", 130, 8, 0.6), ("full", full, z_full, 1.2))
    else:
        views = (("ring", 130, 130, 0.6), ("full", full, full, 1.2))
    sets = (("", ROLES, ""),  # both body types together, then each one by itself
            ("_MP", ROLES[:1], ": massive planetesimals only"),
            ("_TP", ROLES[1:], ": test particles only"))
    for (tag, roles, what), (view, lim, vlim, size) in [(r, v) for r in sets for v in views]:
        if len(roles) == 1:
            size *= 1.6  # a single body type: slightly bigger points
        fig, axes = plt.subplots(len(PLANET_ORDER), 3,
                                 figsize=(14, 1.9 * len(PLANET_ORDER)) if edge_on else (10.5, 3.4 * len(PLANET_ORDER)),
                                 sharex=True, sharey=True)
        for row, planet in enumerate(PLANET_ORDER):
            for col, psd in enumerate(PSD_Q):
                ax = axes[row, col]
                run_df = df[(df["planet"] == planet) & (df["psd"] == psd)]
                if row == 0:
                    ax.set_title(f"q = {PSD_Q[psd]} ({psd})")
                if col == 0:
                    ax.set_ylabel(PLANET_TEX[planet] + ("" if planet == "none" else " planet") + f"\n{vname} (AU)")
                if not edge_on:
                    ax.set_aspect("equal")
                ax.set_xlim(-lim, lim)
                ax.set_ylim(-vlim, vlim)
                if edge_on and view == "full":  # keep end labels from colliding between panels
                    ax.set_xticks(np.arange(-lim + 200, lim, 200))
                if run_df.empty:
                    ax.text(0.5, 0.5, f"not at {T_FINAL / 1e6:.0f} Myr yet", transform=ax.transAxes,
                            ha="center", va="center", color="0.5", fontsize=9)
                    continue
                for role, lab in reversed(roles):  # massive planetesimals drawn on top
                    b = run_df[run_df["role"] == role]
                    ax.scatter(b["x_AU"], b[vert], s=size, color=ROLE_COLOURS[role], alpha=0.6,
                               linewidths=0, label=lab, rasterized=True)
                ax.plot(0, 0, "*", color="gold", markeredgecolor="k", markersize=7, label="star")
                gp = run_df[run_df["role"] == "giant_planet"]
                if len(gp):
                    ax.plot(gp["x_AU"], gp[vert], "o", color="k", markersize=5, label="planet")
                    a_gp = gp["a_AU"].iloc[0]
                    note = f"planet a = {a_gp:.0f} AU"
                    if abs(gp["x_AU"].iloc[0]) > lim or abs(gp[vert].iloc[0]) > vlim:
                        note += " (off this view)"
                    ax.text(0.02, 0.02, note, transform=ax.transAxes, fontsize=6.5, color="0.25")
                ax.grid(alpha=0.2, linewidth=0.5)
        for ax in axes[-1]:
            ax.set_xlabel("x (AU)")
        from matplotlib.lines import Line2D
        handles = [Line2D([], [], ls="", marker="o", ms=5, color=ROLE_COLOURS[role], label=lab) for role, lab in roles]
        handles += [Line2D([], [], ls="", marker="*", ms=9, color="gold", mec="k", label="star"),
                    Line2D([], [], ls="", marker="o", ms=6, color="k", label="planet")]
        fig.legend(handles=handles, loc="upper center", ncol=4, frameon=False, bbox_to_anchor=(0.5, 1.0))
        kind = (f"Edge-on positions (x-z; z stretched {lim / vlim:.0f}x)" if edge_on
                else "Face-on positions (x-y)")
        fig.suptitle(f"{kind} at t = {T_FINAL / 1e6:.0f} Myr, each run, raw (no Rayleigh cut)"
                     + what + ("" if view == "ring" else " (full extent)") + disk_filter.NOTE, y=1.015)
        fig.tight_layout(rect=(0, 0, 1, 0.99))
        out = OUT.with_name(OUT.stem.replace("a_histogram", "xz" if edge_on else "xy") + f"_per_run_{view}.png")
        fig.savefig(out, dpi=170, bbox_inches="tight")
        plt.close(fig)
        print(f"saved {out}")


if __name__ == "__main__":
    if "--read" in sys.argv:
        read_archives()
    elif "--xy" in sys.argv:
        plot_xy()
    elif "--xz" in sys.argv:
        plot_xy(edge_on=True)
    elif "--per-run" in sys.argv:
        plot_per_run()
    else:
        plot()

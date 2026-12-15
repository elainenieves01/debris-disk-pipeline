"""
plot_lorentzian_rms_120au_cut.py  [R_CUT_AU ...]   (default 120)

RMS e and RMS inclination vs time (log-log) for every completed 10 Myr Lorentzian
PSD2 run, leaving out every massive planetesimal that ever reaches the cut radius (default 120 AU) from the star.

"Reaches the cut" = heliocentric distance r >= the cut radius at any snapshot, or the body was
removed from the simulation during the run (an escape past exit_max_distance, which
is > the cut radius, even if no snapshot caught it beyond it). Like the Rayleigh cut, this
is a property of a body: a flagged body is left out at every snapshot, so the curves
always follow the same set of bodies. This cut REPLACES the Rayleigh sigma cut used
in the other overlays (no Rayleigh cut is applied here).

Same colours / line styles as plot_lorentzian_rms_e_overlay.py; the e figure keeps
the onset-of-fragmentation line (RMS e = 0.01) and the time each curve reaches it.

Every curve also gets a power-law fit (whole run, and t >= 1e5 yr) and each figure a
slope-1/4 reference line.

Each cut radius given on the command line gets its own pair of figures; each archive
is read once for all of them.

Writes, for each R in the cut radii:
        calibration/rms_e_lorentzian_overlay_<R>AU_cut.png
        calibration/rms_inc_lorentzian_overlay_<R>AU_cut.png
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

import plot_all_rms_e_overlay as base  # noqa: E402
from plot_all_rms_inc_overlay import clean  # noqa: E402
from plot_lorentzian_rms_e_overlay import (  # noqa: E402
    PLANET_LABELS, PLANET_STYLES, PSD_COLOURS, add_fits, add_quarter_slope, completed_runs,
    fit_txt)
from summary_figures import build_snapshot_table, get_times  # noqa: E402

R_CUT_DEFAULT = 120.0  # AU


def flagged_bodies(df, r_cut):
    """Names of MPs that ever reach r >= r_cut (heliocentric) or are removed mid-run."""
    star = df[df["role"] == "star"].set_index("snapshot")[["x_AU", "y_AU", "z_AU"]]
    mp = df[df["role"] == "massive_planetesimal"]
    s = star.loc[mp["snapshot"]].to_numpy()
    r = np.linalg.norm(mp[["x_AU", "y_AU", "z_AU"]].to_numpy() - s, axis=1)
    far = set(mp["name"].to_numpy()[r >= r_cut])
    last = mp["snapshot"].max()
    removed = set(mp["name"]) - set(mp.loc[mp["snapshot"] == last, "name"])
    return far | removed, len(far), len(removed)


def rms_curve(mp, column, snapshots):
    return (mp.groupby("snapshot")[column].apply(lambda x: np.sqrt(np.mean(x ** 2)))
            .reindex(snapshots).to_numpy())


def style(ax, ylabel, title):
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Time (yr)")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(alpha=0.25, linewidth=0.6, which="both")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1), fontsize=8, frameon=False)


def main(cuts):
    figs = {c: (plt.subplots(figsize=(9, 5.5)), plt.subplots(figsize=(9, 5.5))) for c in cuts}
    first = {c: ([], []) for c in cuts}
    for run in completed_runs():
        psd, planet = run.split("_")[3:5]
        psd = psd[-1]
        cfg = yaml.safe_load((base.OUTPUTS / run / "config.yaml").read_text())
        q = cfg["massive_planetesimals"]["distribution"]["slope"]
        df = build_snapshot_table(base.OUTPUTS / run / f"{run}.bin")
        n_mp = df.loc[(df["role"] == "massive_planetesimal") & (df["snapshot"] == 0), "name"].nunique()
        snapshots = sorted(df["snapshot"].unique())
        times = get_times(df)
        for c in cuts:
            (_, ax_e), (_, ax_i) = figs[c]
            flagged, n_far, n_removed = flagged_bodies(df, c)
            mp = df[(df["role"] == "massive_planetesimal") & ~df["name"].isin(flagged)]
            te, rms_e = clean(times, rms_curve(mp, "e", snapshots))
            ti, rms_i = clean(times, rms_curve(mp, "inc_deg", snapshots))
            kept = n_mp - len(flagged)
            head = f"PSD2{psd}, {PLANET_LABELS[planet]} planet, q = {q} ({kept}/{n_mp} MPs kept)"
            t_on = base.onset_time(te, rms_e)
            onset_txt = ("$\\leq$ 1e4 yr (above at first output)"
                         if t_on is not None and t_on <= te[0] * 1.0001 else base.fmt_onset(t_on))
            first[c][0].append(rms_e[0])
            first[c][1].append(rms_i[0])
            fit_e = fit_txt(*add_fits(ax_e, te, rms_e, PSD_COLOURS[psd]))
            fit_i = fit_txt(*add_fits(ax_i, ti, rms_i, PSD_COLOURS[psd]))
            ax_e.plot(te, rms_e, color=PSD_COLOURS[psd], linestyle=PLANET_STYLES[planet],
                      linewidth=1.8, label=f"{head}; t$_{{onset}}$ {onset_txt}; {fit_e}")
            if t_on is not None:
                ax_e.plot([t_on], [base.E_ONSET], "o", color=PSD_COLOURS[psd],
                          markeredgecolor="black", markersize=6, zorder=6)
            ax_i.plot(ti, rms_i, color=PSD_COLOURS[psd], linestyle=PLANET_STYLES[planet],
                      linewidth=1.8, label=f"{head}; final RMS i = {rms_i[-1]:.3f}$^\\circ$; {fit_i}")
            print(f"[{c:g} AU] {run}: {len(flagged)} MPs cut (r >= {c:g} AU in a snapshot: {n_far}, "
                  f"removed mid-run: {n_removed}); onset = {base.fmt_onset(t_on)}, "
                  f"final RMS e = {rms_e[-1]:.3e}, final RMS inc = {rms_i[-1]:.3e} deg")

    for c in cuts:
        (fig_e, ax_e), (fig_i, ax_i) = figs[c]
        add_quarter_slope(ax_e, 0.5 * min(first[c][0]))
        add_quarter_slope(ax_i, 0.5 * min(first[c][1]))
        ax_e.axhline(base.E_ONSET, color="crimson", linestyle="-.", linewidth=1.2, zorder=1,
                     label=f"Fragmentation onset (RMS e = {base.E_ONSET}); dots = time reached")
        style(ax_e, f"RMS eccentricity (MPs that stay inside {c:g} AU)",
              f"RMS Eccentricity vs Time: 10 Myr Lorentzian PSD2 runs, MPs reaching {c:g} AU removed")
        style(ax_i, f"RMS inclination (deg) (MPs that stay inside {c:g} AU)",
              f"RMS Inclination vs Time: 10 Myr Lorentzian PSD2 runs, MPs reaching {c:g} AU removed")
        for fig, name in ((fig_e, f"rms_e_lorentzian_overlay_{c:g}AU_cut.png"),
                          (fig_i, f"rms_inc_lorentzian_overlay_{c:g}AU_cut.png")):
            out = base.OUT_DIR / name
            fig.savefig(out, dpi=200, bbox_inches="tight")
            plt.close(fig)
            print(f"saved {out}")


if __name__ == "__main__":
    main([float(x) for x in sys.argv[1:]] or [R_CUT_DEFAULT])

"""
plot_lorentzian_rms_e_overlay.py

Overlay the massive-planetesimal RMS e vs time (log-log) of every *completed* 10 Myr
Lorentzian PSD2 run (outputs/SS_800MP_10Myr_PSD2*_lorentzian), with the onset-of-fragmentation
line at RMS e = 0.01. Each legend entry gives the planet, the total disk mass (sum of the
massive-planetesimal masses in distribution.csv) and the radius-slope q of the simulation.

Colour = size distribution (PSD2 A/B/C), linestyle = planet mass.

Writes: calibration/rms_e_lorentzian_overlay.png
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

PSD_COLOURS = {"A": "#2a78d6", "B": "#eb6834", "C": "#2f9e6b"}
PLANET_STYLES = {"none": "-", "1Mearth": (0, (1, 1)), "10Mearth": (0, (5, 1)),
                 "25Mearth": (0, (5, 1, 1, 1, 1, 1)), "50Mearth": (0, (3, 1, 1, 1)),
                 "100Mearth": "--", "500Mearth": "-.", "1Mjup": ":"}
PLANET_LABELS = {"none": "no planet", "1Mearth": "1 M$_\\oplus$",
                 "25Mearth": "25 M$_\\oplus$", "10Mearth": "10 M$_\\oplus$", "50Mearth": "50 M$_\\oplus$",
                 "100Mearth": "100 M$_\\oplus$", "500Mearth": "500 M$_\\oplus$",
                 "1Mjup": "1 M$_{Jup}$"}


def add_fits(ax, t, y, colour):
    """Draw the power-law fits y = A t^p of a curve and return (p_all, p_late).

    Thin dotted line in the run colour = fit over the whole run; thin black line =
    fit over t >= base.FIT_T_MIN (1e5 yr), as in the other overlays.
    """
    np_ = np
    p_all, a_all = np_.polyfit(np_.log10(t), np_.log10(y), 1)
    ax.plot(t, 10 ** (p_all * np_.log10(t) + a_all), color=colour, linestyle=":",
            linewidth=0.9, alpha=0.9, zorder=4)
    late = t >= FIT_MIN
    p_late, a_late = np_.polyfit(np_.log10(t[late]), np_.log10(y[late]), 1)
    ax.plot(t[late], 10 ** (p_late * np_.log10(t[late]) + a_late), color="black",
            linestyle="-", linewidth=0.7, alpha=0.8, zorder=5)
    return p_all, p_late


def fit_txt(p_all, p_late):
    return f"p = {p_all:.2f} (all), {p_late:.2f} (t$\\geq${FIT_TEX} yr)"


def add_quarter_slope(ax, y0, t_end=1e7):
    """Reference line of slope 1/4 (y $\\propto$ t^1/4) through y0 at t = 1e4 yr."""
    t_ref = np.array([1e4, t_end])
    ax.plot(t_ref, y0 * (t_ref / 1e4) ** 0.25, color="black", linestyle="--", linewidth=1.5,
            label="Reference slope 1/4 ($\\propto$ t$^{1/4}$)")
    ax.plot([], [], color="black", linewidth=0.7, label=f"Fit of each curve, t $\\geq$ {FIT_TEX} yr")
    ax.plot([], [], color="grey", linestyle=":", linewidth=0.9, label="Fit of each curve, whole run (run colour)")


# Run set: "" = massive-planetesimal-only runs, "1000TP" = runs that also carry 1000 test particles.
# Select with `python plot_lorentzian_rms_*_overlay.py 1000TP` (default: no test particles).
VARIANT = sys.argv[1] if len(sys.argv) > 1 else ""
GLOB = f"SS_800MP_{VARIANT + '_' if VARIANT else ''}10Myr_PSD2*_lorentzian"
SUFFIX = f"_{VARIANT}" if VARIANT else ""
IDX = 4 if VARIANT else 3  # position of the PSD token in the run name

# Optional flags after the run set:
#   --fit-min 1e6  start of the late-time fit (default 1e5 yr); other values add "_fit1e6" to the file name
#   --cached       use the curves saved by fit_lorentzian_late_slopes.py instead of reading the .bin files
FIT_MIN = float(sys.argv[sys.argv.index("--fit-min") + 1]) if "--fit-min" in sys.argv else base.FIT_T_MIN
FIT_TAG = "" if FIT_MIN == base.FIT_T_MIN else f"_fit1e{np.log10(FIT_MIN):.0f}"
FIT_TEX = f"10$^{np.log10(FIT_MIN):.0f}$"
CACHED = "--cached" in sys.argv
#   --tmax 2e7     end of the record (default 1e7 yr = the 10 Myr runs); other values use their own
#                  saved curves and add e.g. "_20Myr" to every file name
TMAX = float(sys.argv[sys.argv.index("--tmax") + 1]) if "--tmax" in sys.argv else 1e7
TMAX_TAG = "" if TMAX == 1e7 else f"_{TMAX / 1e6:.0f}Myr"
#   --tp           test particles instead of massive planetesimals (saved curves only, so --cached
#                  is needed); "_TP" is added to every file name
TP = "--tp" in sys.argv
ROLE = "test_particle" if TP else "massive_planetesimal"
ROLE_TAG = "_TP" if TP else ""
ROLE_LABEL = "test particles" if TP else "massive planetesimals"
ROLE_SHORT = "TPs" if TP else "MPs"
#   --raw          curves with no Rayleigh cut (saved by make_raw_curves.py, so --cached is needed);
#                  "_raw" is added to every file name
RAW = "--raw" in sys.argv
if RAW:
    ROLE_TAG += "_raw"
    ROLE_LABEL += " (raw, no Rayleigh cut)"
#   --disk         only bodies with 85 <= a <= 130 AU at each snapshot, no Rayleigh cut
#                  (make_raw_curves.py --disk); "_disk" is added to every file name
DISK = "--disk" in sys.argv
if DISK:
    ROLE_TAG += "_disk"
    ROLE_LABEL += " (85 <= a <= 130 AU)"
if (TP or RAW or DISK) and not CACHED and Path(sys.argv[0]).name.startswith("plot_lorentzian_rms_"):
    raise SystemExit("--tp / --raw / --disk need --cached: read the curves first")
CURVES_CSV = base.OUT_DIR / "data" / f"lorentzian_rms_curves{SUFFIX}{TMAX_TAG}{ROLE_TAG}.csv"


def cached_curve(run, quantity):
    """(t, y) of one run from calibration/data/lorentzian_rms_curves<suffix>.csv."""
    curves = pd.read_csv(CURVES_CSV)
    c = curves[(curves["run"] == run) & (curves["quantity"] == quantity)]
    if c.empty:
        raise SystemExit(f"{run} is not in the saved curves; rerun fit_lorentzian_late_slopes.py")
    return c["time_yr"].to_numpy(), c["value"].to_numpy()


def disk_mass(run):
    """Total massive-planetesimal mass (Mearth) from the run's distribution.csv.

    If that file is empty/unreadable (seen on two PSD2C runs), fall back, read-only, to
    a sibling run with the same PSD2 label, whose distribution.csv is identical.
    """
    for d in [run] + sorted(r.name for r in base.OUTPUTS.glob(GLOB)
                            if r.name.split("_")[IDX] == run.split("_")[IDX]):
        try:
            m = pd.read_csv(base.OUTPUTS / d / "distribution.csv")["mass_earth"].sum()
        except (pd.errors.EmptyDataError, FileNotFoundError, KeyError):
            continue
        if d != run:
            print(f"WARNING: {run}/distribution.csv is empty; using {d}'s (same PSD)", flush=True)
        return m
    raise RuntimeError(f"no readable distribution.csv for {run} or a same-PSD sibling")


def completed_runs():
    if CACHED:
        # the saved curves are a frozen record; runs that have since been restarted
        # (e.g. extended past 10 Myr) no longer carry an "outcome" and must stay in
        curves = pd.read_csv(CURVES_CSV,
                             usecols=["run"])
        order = list(PLANET_STYLES)
        return sorted(curves["run"].unique(),
                      key=lambda r: (r.split("_")[IDX], order.index(r.split("_")[IDX + 1])))
    runs = []
    for d in sorted(base.OUTPUTS.glob(GLOB)):
        meta = d / "run_metadata.yaml"
        if (d / f"{d.name}.bin").exists() and meta.exists() \
                and yaml.safe_load(meta.read_text()).get("outcome") == "completed":
            runs.append(d.name)
    order = list(PLANET_STYLES)
    return sorted(runs, key=lambda r: (r.split("_")[IDX], order.index(r.split("_")[IDX + 1])))


def main():
    fig, ax = plt.subplots(figsize=(9, 5.5))
    y_first = []
    for run in completed_runs():
        psd, planet = run.split("_")[IDX:IDX + 2]
        psd = psd[-1]
        cfg = yaml.safe_load((base.OUTPUTS / run / "config.yaml").read_text())
        q = cfg["massive_planetesimals"]["distribution"]["slope"]
        m_disk = disk_mass(run)
        t, rms = cached_curve(run, "rms_e") if CACHED else base.load_curves(run)[1:]
        keep = t > 0
        t, rms = t[keep], rms[keep]
        t_on = base.onset_time(t, rms)
        # the first output is at t = 1e4 yr; already above the line there means only an upper bound
        onset_txt = ("$\\leq$ 1e4 yr (above at first output)" if t_on is not None and t_on <= t[0] * 1.0001
                     else base.fmt_onset(t_on))
        label = (f"PSD2{psd}, {PLANET_LABELS[planet]}{'' if planet == 'none' else ' planet'}: M$_{{disk}}$ = {m_disk:.2f} M$_\\oplus$, "
                 f"q = {q}; t$_{{onset}}$ {onset_txt}")
        y_first.append(rms[0])
        p_all, p_late = add_fits(ax, t, rms, PSD_COLOURS[psd])
        label += f"; {fit_txt(p_all, p_late)}"
        ax.plot(t, rms, color=PSD_COLOURS[psd], linestyle=PLANET_STYLES[planet],
                linewidth=1.8, label=label)
        if t_on is not None:
            ax.plot([t_on], [base.E_ONSET], "o", color=PSD_COLOURS[psd], markeredgecolor="black",
                    markersize=6, zorder=6)
        print(f"{run}: M_disk = {m_disk:.3f} Mearth, q = {q}, onset = {base.fmt_onset(t_on)}, "
              f"final RMS e = {rms[-1]:.3e}")
    add_quarter_slope(ax, 0.5 * min(y_first), t_end=TMAX)
    ax.axhline(base.E_ONSET, color="crimson", linestyle="-.", linewidth=1.2, zorder=1,
               label=f"Fragmentation onset (RMS e = {base.E_ONSET}); dots = time reached")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Time (yr)")
    ax.set_ylabel(f"RMS eccentricity ({ROLE_SHORT})")
    ax.set_title(f"RMS Eccentricity of {ROLE_LABEL} vs Time: completed {TMAX / 1e6:.0f} Myr Lorentzian PSD2 runs")
    ax.grid(alpha=0.25, linewidth=0.6, which="both")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1), fontsize=8, frameon=False)
    out = base.OUT_DIR / f"rms_e_lorentzian_overlay{SUFFIX}{TMAX_TAG}{ROLE_TAG}{FIT_TAG}.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    print(f"saved {out}")


if __name__ == "__main__":
    main()

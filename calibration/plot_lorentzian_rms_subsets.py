"""
plot_lorentzian_rms_subsets.py

The RMS e / RMS inc overlays split into smaller figures, from the saved curves (no archive
needed; run fit_lorentzian_late_slopes.py first):

  * by slope: one figure per radius slope q (PSD2A q = 2.5, PSD2B q = 3.5, PSD2C q = 4.2),
    every planet mass in it, coloured by planet mass;
  * by planet: one figure per planet mass (no planet, 1 Mearth ... 1 MJup), the three
    slopes in it, coloured by PSD as in the full overlays.

Each figure has RMS e (left, with the fragmentation-onset line) and RMS inc (right); each
legend entry gives the late-time power-law slope p for t >= 1e5 yr and t >= 1e6 yr, and both
fits are drawn (thin black solid: t >= 1e5 yr; thin black dashed: t >= 1e6 yr).

    python plot_lorentzian_rms_subsets.py 1000TP --tmax 2e7     # 20 Myr record
    python plot_lorentzian_rms_subsets.py 1000TP                # 10 Myr record
    python plot_lorentzian_rms_subsets.py 1000TP --tmax 2e7 --tp  # test particles

Writes: calibration/rms_lorentzian_subsets<suffix><tmax tag>/by_q_<q>.png, by_planet_<planet>.png
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
if "--cached" not in sys.argv:
    sys.argv.append("--cached")  # read by the overlay module at import: use the saved curves

import matplotlib  # noqa: E402

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import yaml  # noqa: E402

import plot_lorentzian_rms_e_overlay as lor  # noqa: E402

base = lor.base
FIT_STARTS = ((1e5, "-"), (1e6, "--"))
PSD_Q = {}  # filled from the configs: PSD letter -> q
PLANET_ORDER = list(lor.PLANET_STYLES)
_cmap = plt.get_cmap("viridis")
# no planet in dark grey, planets from dark purple (light planet) to yellow-green (heavy planet);
# the palest end of viridis is left out, it is hard to see on white
PLANET_COLOURS = {"none": "#555555"}
PLANET_COLOURS.update({p: _cmap(0.88 * i / (len(PLANET_ORDER) - 2))
                       for i, p in enumerate(PLANET_ORDER[1:])})


def slope_fits(ax, t, y):
    """Draw both late-time fits; return the slopes in FIT_STARTS order."""
    ps = []
    for t_min, ls in FIT_STARTS:
        late = t >= t_min
        p, a = np.polyfit(np.log10(t[late]), np.log10(y[late]), 1)
        ax.plot(t[late], 10 ** (p * np.log10(t[late]) + a), color="black", linestyle=ls,
                linewidth=0.7, alpha=0.8, zorder=5)
        ps.append(p)
    return ps


def draw(runs, colour_of, label_of, title, out):
    fig, (ax_e, ax_i) = plt.subplots(1, 2, figsize=(15, 6))
    firsts = {"e": [], "i": []}
    for run in runs:
        psd, planet = run.split("_")[lor.IDX:lor.IDX + 2]
        colour = colour_of(psd[-1], planet)
        label = label_of(psd[-1], planet)
        for ax, quantity, key in ((ax_e, "rms_e", "e"), (ax_i, "rms_inc_deg", "i")):
            t, y = lor.cached_curve(run, quantity)
            ok = t > 0
            t, y = t[ok], y[ok]
            p5, p6 = slope_fits(ax, t, y)
            txt = f"{label}: p = {p5:.2f} (t$\\geq$10$^5$), {p6:.2f} (t$\\geq$10$^6$)"
            if key == "e":
                t_on = base.onset_time(t, y)
                if t_on is not None:
                    ax.plot([t_on], [base.E_ONSET], "o", color=colour, markeredgecolor="black",
                            markersize=6, zorder=6)
                    txt += f"; t$_{{onset}}$ {t_on:.1e} yr" if t_on > t[0] * 1.0001 \
                        else "; t$_{onset}$ $\\leq$ 1e3 yr"
            else:
                txt += f"; final {y[-1]:.2f}$^\\circ$"
            ax.plot(t, y, color=colour, linewidth=1.8, label=txt)
            firsts[key].append(y[0])
    for ax, key, ylabel in ((ax_e, "e", "RMS eccentricity"), (ax_i, "i", "RMS inclination (deg)")):
        t_ref = np.array([1e4, lor.TMAX])
        ax.plot(t_ref, 0.5 * min(firsts[key]) * (t_ref / 1e4) ** 0.25, color="black",
                linestyle=":", linewidth=1.5, label="reference slope 1/4")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("Time (yr)")
        ax.set_ylabel(f"{ylabel}, {lor.ROLE_LABEL}")
        ax.grid(alpha=0.25, linewidth=0.6, which="both")
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    ax_e.axhline(base.E_ONSET, color="crimson", linestyle="-.", linewidth=1.2, zorder=1,
                 label=f"fragmentation onset (RMS e = {base.E_ONSET})")
    ax_e.set_title("RMS e")
    ax_i.set_title("RMS inclination")
    for ax in (ax_e, ax_i):
        ax.legend(fontsize=7.5, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12))
    fig.suptitle(f"{lor.ROLE_LABEL[0].upper()}{lor.ROLE_LABEL[1:]}: {title} — {lor.TMAX / 1e6:.0f} Myr record (fits: black solid t$\\geq$10$^5$ yr, "
                 f"black dashed t$\\geq$10$^6$ yr)"
                 + ("\nSHORT RUN SIMULATION INCLUDED" if lor.ROLE_TAG.endswith("_combined") else ""))
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"saved {out.relative_to(base.REPO_ROOT)} ({len(runs)} runs)")


def main():
    runs = lor.completed_runs()  # from the saved curves, in PSD then planet-mass order
    for run in runs:
        psd = run.split("_")[lor.IDX][-1]
        cfg = yaml.safe_load((base.OUTPUTS / run / "config.yaml").read_text())
        PSD_Q.setdefault(psd, cfg["massive_planetesimals"]["distribution"]["slope"])
    out_dir = base.OUT_DIR / f"rms_lorentzian_subsets{lor.SUFFIX}{lor.TMAX_TAG}{lor.ROLE_TAG}"
    out_dir.mkdir(exist_ok=True)

    planet_name = lambda pl: lor.PLANET_LABELS[pl] + ("" if pl == "none" else " planet")  # noqa: E731
    for psd, q in sorted(PSD_Q.items()):
        subset = [r for r in runs if r.split("_")[lor.IDX][-1] == psd]
        draw(subset, lambda _psd, pl: PLANET_COLOURS[pl], lambda _psd, pl: planet_name(pl),
             f"Slope q = {q} (PSD2{psd}), all planet masses", out_dir / f"by_q_{q}.png")
    for planet in PLANET_ORDER:
        subset = [r for r in runs if r.split("_")[lor.IDX + 1] == planet]
        if not subset:
            continue
        draw(subset, lambda psd, _pl: lor.PSD_COLOURS[psd],
             lambda psd, _pl: f"q = {PSD_Q[psd]} (PSD2{psd})",
             f"{planet_name(planet)[0].upper()}{planet_name(planet)[1:]}, all slopes", out_dir / f"by_planet_{planet}.png")


if __name__ == "__main__":
    main()

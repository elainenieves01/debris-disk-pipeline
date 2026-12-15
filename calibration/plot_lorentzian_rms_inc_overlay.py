"""
plot_lorentzian_rms_inc_overlay.py

Inclination counterpart of plot_lorentzian_rms_e_overlay.py: overlay the
massive-planetesimal RMS inclination (deg) vs time (log-log) of every *completed*
10 Myr Lorentzian PSD2 run, with the same colours (PSD2 A/B/C) and line styles
(planet mass) as the eccentricity overlay.

The bodies are the ones the eccentricity overlay keeps (Rayleigh sigma cut on e;
see plot_all_rms_inc_overlay.load_inclination), so the two figures describe the
same set of bodies. Repeated snapshot times (checkpoint restarts) are dropped.

Each curve gets a power-law fit (whole run, and t >= 1e5 yr) and a slope-1/4 reference line is drawn.

Writes: calibration/rms_inc_lorentzian_overlay.png
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

import plot_all_rms_e_overlay as base  # noqa: E402
from plot_all_rms_inc_overlay import clean, load_inclination  # noqa: E402
from plot_lorentzian_rms_e_overlay import (  # noqa: E402
    PLANET_LABELS, PLANET_STYLES, PSD_COLOURS, IDX, TMAX, TMAX_TAG, disk_mass, CACHED, FIT_TAG, cached_curve, SUFFIX, ROLE_TAG, ROLE_LABEL, ROLE_SHORT, add_fits, add_quarter_slope, completed_runs,
    fit_txt)


def main():
    fig, ax = plt.subplots(figsize=(9, 5.5))
    y_first = []
    for run in completed_runs():
        psd, planet = run.split("_")[IDX:IDX + 2]
        psd = psd[-1]
        cfg = yaml.safe_load((base.OUTPUTS / run / "config.yaml").read_text())
        q = cfg["massive_planetesimals"]["distribution"]["slope"]
        m_disk = disk_mass(run)
        t, rms = cached_curve(run, "rms_inc_deg") if CACHED else load_inclination(run)[1:]
        t, rms = clean(t, rms)
        label = (f"PSD2{psd}, {PLANET_LABELS[planet]}{'' if planet == 'none' else ' planet'}: M$_{{disk}}$ = {m_disk:.2f} M$_\\oplus$, "
                 f"q = {q}; final RMS i = {rms[-1]:.3f}$^\\circ$")
        y_first.append(rms[0])
        p_all, p_late = add_fits(ax, t, rms, PSD_COLOURS[psd])
        label += f"; {fit_txt(p_all, p_late)}"
        ax.plot(t, rms, color=PSD_COLOURS[psd], linestyle=PLANET_STYLES[planet],
                linewidth=1.8, label=label)
        print(f"{run}: q = {q}, first RMS inc = {rms[0]:.3e} deg, final RMS inc = {rms[-1]:.3e} deg "
              f"at t = {t[-1]:.3g} yr")
    add_quarter_slope(ax, 0.5 * min(y_first), t_end=TMAX)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Time (yr)")
    ax.set_ylabel(f"RMS inclination (deg) ({ROLE_SHORT})")
    ax.set_title(f"RMS Inclination of {ROLE_LABEL} vs Time: completed {TMAX / 1e6:.0f} Myr Lorentzian PSD2 runs")
    ax.grid(alpha=0.25, linewidth=0.6, which="both")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1), fontsize=8, frameon=False)
    out = base.OUT_DIR / f"rms_inc_lorentzian_overlay{SUFFIX}{TMAX_TAG}{ROLE_TAG}{FIT_TAG}.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    print(f"saved {out}")


if __name__ == "__main__":
    main()

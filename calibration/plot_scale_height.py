"""Disk aspect ratio H/r vs time from the RMS inclination curves (20 Myr, Rayleigh cut included):
    h = H/r = i_rms / sqrt(2)   (i_rms in radians)
Output: scale_height_vs_time_1000TP_20Myr.png"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PLANETS = {"none": ("no planet", "0.6"), "1Mearth": ("1 M$_\\oplus$", "#440154"),
           "10Mearth": ("10 M$_\\oplus$", "#443983"), "25Mearth": ("25 M$_\\oplus$", "#31688e"),
           "50Mearth": ("50 M$_\\oplus$", "#21918c"), "100Mearth": ("100 M$_\\oplus$", "#35b779"),
           "1Mjup": ("1 M$_{Jup}$ (318 M$_\\oplus$)", "#e6a100"), "500Mearth": ("500 M$_\\oplus$", "#d6336c")}
PSDS = {"PSD2A": 2.5, "PSD2B": 3.5, "PSD2C": 4.2}
RAW = "_raw" if "--raw" in __import__("sys").argv else "_disk" if "--disk" in __import__("sys").argv else ""
R_REF = 100.0  # AU, for the right-hand H axis

fig, axes = plt.subplots(2, 3, figsize=(15, 8.5), sharex=True, sharey=True)
for r, (suffix, lab) in enumerate((("", "massive planetesimals"), ("_TP", "test particles"))):
    d = pd.read_csv(f"data/lorentzian_rms_curves_1000TP_20Myr{suffix}{RAW}.csv")
    d = d[(d.quantity == "rms_inc_deg") & (d.time_yr > 0)].copy()
    d["h"] = np.radians(d.value) / np.sqrt(2)
    d["psd"] = d.run.str.extract(r"(PSD2[ABC])")
    d["planet"] = d.run.str.extract(r"PSD2[ABC]_(\w+)_lorentzian")
    for c, (psd, q) in enumerate(PSDS.items()):
        ax = axes[r, c]
        finals = []
        for planet, (tex, colour) in PLANETS.items():
            s = d[(d.psd == psd) & (d.planet == planet)].sort_values("time_yr")
            if not s.empty:
                ax.plot(s.time_yr, s.h, color=colour, lw=1.2, label=tex)
                finals.append((tex.split(" (")[0], colour, s.h.iloc[-1] * R_REF, s.time_yr.iloc[-1]))
        ax.text(0.98, 0.50, f"H at {R_REF:.0f} AU, t = 20 Myr (AU)", transform=ax.transAxes, ha="right", fontsize=7.5)
        for k, (name, colour, H, t_end) in enumerate(finals):
            note = "" if t_end >= 1.999e7 else f" (at {t_end / 1e6:.0f} Myr)"
            ax.text(0.98, 0.45 - 0.052 * k, f"{name}: {H:.2f}{note}", transform=ax.transAxes,
                    ha="right", fontsize=7.5, color=colour)
        ax.set_xscale("log"); ax.set_yscale("log"); ax.grid(alpha=0.2)
        ax.set_title(f"{lab}, q = {q}")
        if c == 0:
            ax.set_ylabel("aspect ratio h = H/r")
        if c == 2:
            sec = ax.secondary_yaxis("right", functions=(lambda h: h * R_REF, lambda H: H / R_REF))
            sec.set_ylabel(f"H at r = {R_REF:.0f} AU (AU)")
        if r == 1:
            ax.set_xlabel("time (yr)")
    print(lab, d[d.time_yr == d.time_yr.max()].groupby("run").h.first().agg(["min", "max"]).round(4).to_dict())
handles = {l: h for ax in axes.flat for h, l in zip(*ax.get_legend_handles_labels())}
order = [t for t, _ in PLANETS.values() if t in handles]
fig.suptitle("Disk scale height vs time" + {"": "", "_raw": " - raw, no Rayleigh cut", "_disk": " - disk only, 85 <= a <= 130 AU"}[RAW], y=0.99)
fig.text(0.5, 0.945, r"$h = \dfrac{H}{r} = \dfrac{i_{\rm rms}}{\sqrt{2}}$,   $i_{\rm rms} = \sqrt{\langle i^2\rangle}$ in radians"
         r"   (Gaussian $\rho(z) \propto e^{-z^2/2H^2}$)", ha="center", va="center", fontsize=12)
fig.legend([handles[t] for t in order], order, loc="upper center", ncol=8, frameon=False, bbox_to_anchor=(0.5, 0.915))
fig.tight_layout(rect=(0, 0, 1, 0.87))
fig.savefig(f"scale_height_vs_time_1000TP_20Myr{RAW}.png", dpi=130)
print("saved")

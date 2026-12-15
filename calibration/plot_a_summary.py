"""Three summary figures (20 Myr, 1000TP, raw / no Rayleigh cut):
  pericenter_vs_a_20Myr_1000TP.png   q=a(1-e) vs a, MPs + TPs, per run
  loss_scatter_fractions_20Myr_1000TP.png  fraction removed / scattered in / scattered out vs planet mass
  rms_vs_planet_mass_1000TP.png      RMS e & inc vs planet mass at 1, 10, 20 Myr (MP solid, TP dashed)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from plot_a_histogram import PLANET_ORDER, PLANET_TEX, PSD_Q, ROLE_COLOURS

PLANET_ORDER = ["none", "1Mearth", "10Mearth", "25Mearth", "50Mearth", "100Mearth", "1Mjup", "500Mearth"]  # by mass (1 Mjup = 318 Mearth)
RAW = "_raw" if "--raw" in __import__("sys").argv else "_disk" if "--disk" in __import__("sys").argv else ""
PSD_COL = {"PSD2A": "#2a78d6", "PSD2B": "#eb6834", "PSD2C": "#2ca06b"}
RING_IN, RING_OUT = 85.0, 130.0
import disk_filter
df = disk_filter.apply(pd.read_csv("data/final_a_20Myr_1000TP.csv"))
df["psd"] = df["run"].str.extract(r"(PSD2[ABC])")
fin = df[(df["stage"] == "final") & df["role"].isin(ROLE_COLOURS)].copy()
ini = df[(df["stage"] == "initial") & df["role"].isin(ROLE_COLOURS)]
fin["q_AU"] = fin["a_AU"] * (1 - fin["e"])

# 1. pericenter vs a
from plot_a_histogram import PLANET_ORDER as GRID_ORDER
fig, axes = plt.subplots(len(GRID_ORDER), 3, figsize=(13, 3.0 * len(GRID_ORDER)), squeeze=False)
for r, planet in enumerate(GRID_ORDER):
    for c, psd in enumerate(PSD_Q):
        ax = axes[r, c]
        f = fin[(fin.planet == planet) & (fin.psd == psd)]
        if f.empty:
            ax.axis("off"); continue
        pl = df[(df.planet == planet) & (df.psd == psd) & (df.role == "giant_planet") & (df.stage == "final")]
        for role, col in ROLE_COLOURS.items():
            b = f[f.role == role]
            ax.scatter(b.a_AU, b.q_AU, s=8 if role == "massive_planetesimal" else 3, color=col, alpha=0.6, rasterized=True)
        if len(pl):
            ax.axhline(pl.a_AU.iloc[0], color="k", lw=0.8, ls="--")
            ax.text(0.98, 0.04, f"planet a = {pl.a_AU.iloc[0]:.0f} AU", transform=ax.transAxes, ha="right", fontsize=7)
        ax.set_xlim(60, 250); ax.set_ylim(60, 120); ax.grid(alpha=0.2)
        if r == 0: ax.set_title(f"q = {PSD_Q[psd]} ({psd})")
        if c == 0: ax.set_ylabel(f"{PLANET_TEX[planet]}{'' if planet == 'none' else ' planet'}\npericenter a(1-e) (AU)")
        if r == len(GRID_ORDER) - 1: ax.set_xlabel("a (AU)")
fig.suptitle("Pericenter vs semimajor axis at 20 Myr (blue = MPs, orange = TPs; dashed = planet a)" + disk_filter.NOTE, y=0.998)
fig.tight_layout(rect=(0, 0, 1, 0.985)); fig.savefig(f"pericenter_vs_a_20Myr_1000TP{disk_filter.TAG}.png", dpi=110); print("saved pericenter")

# 3. loss / scatter fractions (not drawn with --disk: see disk_lost_1000TP.png)
x = np.arange(len(PLANET_ORDER)); w = 0.26
if not disk_filter.DISK:
    cats = [("removed (lost from sim)", None), (f"scattered in (a < {RING_IN:.0f} AU)", "in"), (f"scattered out (a > {RING_OUT:.0f} AU)", "out")]
    fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharex=True)
    for ri, role in enumerate(ROLE_COLOURS):
        for ci, (lab, kind) in enumerate(cats):
            ax = axes[ri, ci]
            for k, psd in enumerate(PSD_Q):
                vals = []
                for planet in PLANET_ORDER:
                    n0 = len(ini[(ini.planet == planet) & (ini.psd == psd) & (ini.role == role)])
                    f = fin[(fin.planet == planet) & (fin.psd == psd) & (fin.role == role)]
                    if n0 == 0 or f.empty: vals.append(np.nan); continue
                    vals.append({None: n0 - len(f), "in": (f.a_AU < RING_IN).sum(), "out": (f.a_AU > RING_OUT).sum()}[kind] / n0)
                ax.bar(x + (k - 1) * w, np.array(vals) * 100, w, color=PSD_COL[psd], label=f"q = {PSD_Q[psd]}")
            ax.set_yscale("symlog", linthresh=0.5); ax.grid(alpha=0.2, axis="y")
            ax.set_title(f"{'massive planetesimals' if role == 'massive_planetesimal' else 'test particles'}: {lab}", fontsize=10)
            if ci == 0: ax.set_ylabel("% of initial bodies")
            ax.set_xticks(x); ax.set_xticklabels([PLANET_TEX[p].replace("no planet", "none") for p in PLANET_ORDER], rotation=30)
    axes[0, 0].legend(frameon=False)
    fig.suptitle("What happens to the bodies at 20 Myr, vs planet mass (empty bar = run missing)")
    fig.tight_layout(); fig.savefig("loss_scatter_fractions_20Myr_1000TP.png", dpi=120); print("saved fractions")

# 4. RMS vs planet mass at fixed times
cur = {"MP": pd.read_csv("data/lorentzian_rms_curves_1000TP_20Myr" + RAW + ".csv"), "TP": pd.read_csv("data/lorentzian_rms_curves_1000TP_20Myr_TP" + RAW + ".csv")}
for d in cur.values(): d["psd"] = d["run"].str.extract(r"(PSD2[ABC])"); d["planet"] = d["run"].str.extract(r"PSD2[ABC]_(\w+)_lorentzian")
times = [1e6, 1e7, 2e7]
fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharex=True)
for ri, qty in enumerate(["rms_e", "rms_inc_deg"]):
    for ci, t in enumerate(times):
        ax = axes[ri, ci]
        for psd in PSD_Q:
            for key, ls in (("MP", "-"), ("TP", "--")):
                d = cur[key]; d = d[(d.quantity == qty) & (d.time_yr == t) & (d.psd == psd)].set_index("planet")["value"]
                ys = [d.get(p, np.nan) for p in PLANET_ORDER]
                ax.plot(x, ys, ls=ls, marker="o", ms=4, color=PSD_COL[psd], label=f"q = {PSD_Q[psd]} {key}")
        ax.set_yscale("log"); ax.grid(alpha=0.2)
        ax.set_title(f"{'RMS e' if qty == 'rms_e' else 'RMS inc (deg)'} at {t/1e6:.0f} Myr")
        ax.set_xticks(x); ax.set_xticklabels([PLANET_TEX[p].replace("no planet", "none") for p in PLANET_ORDER], rotation=30)
        if ci == 0: ax.set_ylabel("RMS e" if qty == "rms_e" else "RMS inc (deg)")
axes[0, 0].legend(frameon=False, fontsize=7, ncol=2)
fig.suptitle("RMS e and inc vs planet mass (solid = MPs, dashed = TPs)" + {"": "", "_raw": " - raw, no Rayleigh cut", "_disk": " - disk only, 85 <= a <= 130 AU"}[RAW])
fig.tight_layout(); fig.savefig(f"rms_vs_planet_mass_1000TP{RAW}.png", dpi=120); print("saved rms")

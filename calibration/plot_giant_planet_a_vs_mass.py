"""Giant-planet mass vs initial semimajor axis for every PSD2 run config, with
the planet's exterior mean-motion resonances (a_res = a_planet * ratio**(2/3)).

    python calibration/plot_giant_planet_a_vs_mass.py

Reads config/SS_800MP*PSD2*_lorentzian.yaml (the planet sits 5 Hill radii inside
the innermost disk body), writes calibration/giant_planet_a_vs_mass.png and the
table behind it (with every resonance position), calibration/data/giant_planet_a_vs_mass.csv.
"""
import csv
import glob
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import yaml

ME, JM = 3.00348959632e-6, 9.5479e-4   # Msun per Earth mass / Jupiter mass
INNER_EDGE_AU = 95.0401                 # innermost disk body (seed 42 draw)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

pts = {}
for f in glob.glob(os.path.join(ROOT, "config", "SS_800MP*PSD2*_lorentzian.yaml")):
    g = (yaml.safe_load(open(f)) or {}).get("giant_planet")
    if not g:
        continue
    m = round(g["mass_jupiter"] * JM / ME, 2)
    pts.setdefault(m, {"a": g["a"], "n": 0})["n"] += 1
pts = dict(sorted(pts.items()))

with open(os.path.join(HERE, "data", "giant_planet_a_vs_mass.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["planet_mass_earth", "planet_a_AU", "n_configs"])
    for m, d in pts.items():
        w.writerow([m, round(d["a"], 4), d["n"]])

INK, MUTED, GRID = "#1f2328", "#656d76", "#e4e7eb"
# Fixed categorical order (validated with the dataviz palette script): blue, pink,
# aqua, orange, violet, yellow, green, by increasing planet mass.
COLORS = ["#2a78d6", "#e87ba4", "#1baf7a", "#eb6834", "#6250d6", "#eda100", "#008300"]
# exterior resonances (period ratio P_particle : P_planet = p : q), first order then others
RESONANCES = [(2, 1), (3, 2), (4, 3), (5, 4), (6, 5), (7, 6), (5, 3), (3, 1), (5, 2)]
XLIM = (60, 150)
DISK = (95.04, 104.92)                  # innermost / outermost disk body (seed 42 draw)

mass_label = lambda m: "1 M$_J$ (318)" if round(m) == 318 else f"{m:g}"

fig, ax = plt.subplots(figsize=(12, 6.5), dpi=200)
ax.axvspan(*DISK, color="#e4e7eb", alpha=0.7, lw=0, zorder=0)
ax.text(sum(DISK) / 2, 2.6, "disk\n95–105 AU", ha="center", va="center", fontsize=9, color=MUTED)

rows = []
for (m, d), color in zip(pts.items(), COLORS):
    a = d["a"]
    ax.scatter([a], [m], s=90, color=color, edgecolor="white", linewidth=1.5, zorder=4)
    ax.annotate(f"a = {a:.2f} AU", (a, m), textcoords="offset points", xytext=(0, -17),
                ha="center", fontsize=8.5, color=INK)
    for p_, q_ in RESONANCES:
        ar = a * (p_ / q_) ** (2 / 3)
        rows.append([m, round(a, 4), f"{p_}:{q_}", round(ar, 3)])
        if ar > XLIM[1]:
            continue
        ax.plot([ar, ar], [m / 1.18, m * 1.18], color=color, lw=2, solid_capstyle="round", zorder=3)
        ax.text(ar, m * 1.24, f"{p_}:{q_}", ha="center", va="bottom", fontsize=6.5, color=INK)

with open(os.path.join(HERE, "data", "giant_planet_resonances.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["planet_mass_earth", "planet_a_AU", "resonance", "resonance_a_AU"])
    w.writerows(rows)

ax.set_yscale("log")
ax.set_xlim(*XLIM)
ax.set_ylim(0.65, 1000)
ax.set_yticks(list(pts))
ax.set_yticklabels([mass_label(m) for m in pts])
ax.minorticks_off()
for lbl, color in zip(ax.get_yticklabels(), COLORS):
    lbl.set_color(INK)
ax.set_xlabel("Semimajor axis (AU)", color=INK)
ax.set_ylabel("Giant planet mass (M$_\\oplus$)", color=INK)
ax.set_title("Giant planet mass vs initial semimajor axis, with exterior mean-motion resonances\n"
             "(planet = dot, 5 Hill radii inside the innermost disk body; resonance = tick, labelled "
             "P$_{particle}$:P$_{planet}$; same for models A, B, C)",
             fontsize=11, color=INK, loc="left")
ax.grid(color=GRID, lw=0.8)
ax.set_axisbelow(True)
for s_ in ("top", "right"):
    ax.spines[s_].set_visible(False)
for s_ in ("left", "bottom"):
    ax.spines[s_].set_color(MUTED)
ax.tick_params(colors=MUTED)
ax.tick_params(axis="y", colors=INK)
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([], [], marker="o", ls="", color=MUTED, markeredgecolor="white", markersize=9, label="planet"),
                   Line2D([], [], color=MUTED, lw=2, label="exterior resonance")],
          loc="center right", frameon=False, fontsize=9, labelcolor=INK)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "giant_planet_a_vs_mass.png"))
print(pts)

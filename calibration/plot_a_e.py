"""a vs e of massive planetesimals and test particles at 20 Myr, one panel per run.
Raw (no Rayleigh cut). Reads data/final_a_20Myr_1000TP.csv (from plot_a_histogram.py --read).
Outputs a_vs_e_20Myr_1000TP{,_zoom}.png; initial bodies shown in grey."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D
from plot_a_histogram import PLANET_ORDER, PLANET_TEX, PSD_Q, ROLE_COLOURS

import disk_filter
df = disk_filter.apply(pd.read_csv("data/final_a_20Myr_1000TP.csv"))
df["psd"] = df["run"].str.extract(r"(PSD2[ABC])")
fin = df[df["stage"] == "final"]
ini = df[(df["stage"] == "initial") & df["role"].isin(ROLE_COLOURS)]

for rtag, roles in {"": ["massive_planetesimal", "test_particle"], "_MP": ["massive_planetesimal"], "_TP": ["test_particle"]}.items():
  for tag, (xlim, ylim, logx) in {"": ((50, None), (0, 1), False), "_zoom": ((60, 200), (0, 0.5), False)}.items():
      fig, axes = plt.subplots(len(PLANET_ORDER), 3, figsize=(13, 3.0 * len(PLANET_ORDER)), squeeze=False)
      for r, planet in enumerate(PLANET_ORDER):
          for c, psd in enumerate(PSD_Q):
              ax = axes[r, c]
              sel = lambda d: d[(d["planet"] == planet) & (d["psd"] == psd)]
              f = sel(fin)
              if f.empty:
                  ax.axis("off"); continue
              i = sel(ini); i = i[i["role"].isin(roles)]
              ax.scatter(i["a_AU"], i["e"], s=2, color="0.8", rasterized=True)
              for role, col in [(x, ROLE_COLOURS[x]) for x in roles]:
                  b = f[f["role"] == role]
                  ax.scatter(b["a_AU"], b["e"], s=8 if role == "massive_planetesimal" else 3,
                             color=col, alpha=0.6, rasterized=True)
              if logx: ax.set_xscale("log")
              ax.set_xlim(xlim[0], xlim[1] if xlim[1] else f["a_AU"].max() * 1.1)
              ax.set_ylim(*ylim)
              if r == 0: ax.set_title(f"q = {PSD_Q[psd]} ({psd})")
              if c == 0: ax.set_ylabel(f"{PLANET_TEX[planet]}\ne" if planet == "none" else f"{PLANET_TEX[planet]} planet\ne")
              if r == len(PLANET_ORDER) - 1: ax.set_xlabel("a (AU)")
              ax.grid(alpha=0.2)
      h = [x for x in [Line2D([], [], ls="", marker="o", ms=5, color=ROLE_COLOURS["massive_planetesimal"], label="massive planetesimals"),
           Line2D([], [], ls="", marker="o", ms=5, color=ROLE_COLOURS["test_particle"], label="test particles"),
           Line2D([], [], ls="", marker="o", ms=5, color="0.8", label="initial")] if (not rtag) or x.get_label() in ("initial", {"_MP":"massive planetesimals","_TP":"test particles"}[rtag])]
      fig.legend(handles=h, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 0.985))
      fig.suptitle("Semimajor axis vs eccentricity at 20 Myr (raw, no Rayleigh cut) - " + {"": "both", "_MP":"massive planetesimals","_TP":"test particles"}[rtag] + disk_filter.NOTE, y=0.999)
      fig.tight_layout(rect=(0, 0, 1, 0.965))
      out = f"a_vs_e_20Myr_1000TP{rtag}{tag}{disk_filter.TAG}.png"
      fig.savefig(out, dpi=110); print("saved", out)

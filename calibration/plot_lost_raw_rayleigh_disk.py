"""Bodies lost at 20 Myr under three definitions:
  Raw           removed from the simulation (escaped past 1000 AU or unbound)
  Rayleigh cut  removed + still present but dropped by the Rayleigh outlier cut
  Disk cut      removed + still present but with a outside 85-130 AU
Output: bodies_lost_raw_rayleigh_disk_20Myr_1000TP.png and .md"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, "../src/utilities")
from rayleigh_cut import rayleigh_outlier_cut

ORDER = ["none", "1Mearth", "10Mearth", "25Mearth", "50Mearth", "100Mearth", "1Mjup", "500Mearth"]
NAME = ["none", "1 M$_\\oplus$", "10 M$_\\oplus$", "25 M$_\\oplus$", "50 M$_\\oplus$", "100 M$_\\oplus$",
        "1 M$_{Jup}$", "500 M$_\\oplus$"]
PSD = {"PSD2A": (2.5, "#2a78d6"), "PSD2B": (3.5, "#eb6834"), "PSD2C": (4.2, "#2ca06b")}
ROLES = {"massive_planetesimal": ("massive planetesimals", 800), "test_particle": ("test particles", 1000)}

df = pd.read_csv("data/final_a_20Myr_1000TP.csv")
df = df[df.stage == "final"]
res = {}
for run, g in df.groupby("run"):
    cfg = yaml.safe_load(open(f"../config/{run}.yaml"))
    psd = run.split("_")[4]
    planet = run.split("_")[5]
    for role, (_, n0) in ROLES.items():
        e = g[g.role == role].e.to_numpy()
        keep = rayleigh_outlier_cut(e, float(cfg["disk"]["emax"]),
                                    float((cfg.get("rayleigh_cut") or {}).get("nsigma", 5)))["keep"]
        res[psd, planet, role] = (n0 - len(e), n0 - int(keep.sum()), n0 - int(g[g.role == role].a_AU.between(85, 130).sum()))

fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharex=True, sharey="row")
x = np.arange(len(ORDER))
for r, (role, (lab, n0)) in enumerate(ROLES.items()):
    for c, (psd, (q, col)) in enumerate(PSD.items()):
        ax = axes[r, c]
        for k, kw in enumerate((dict(color=col), dict(color="white", edgecolor=col, hatch="///"),
                                dict(color=col, alpha=0.35, edgecolor=col))):
            vals = [res[psd, p, role][k] if (psd, p, role) in res else np.nan for p in ORDER]
            bars = ax.bar(x + (k - 1) * 0.28, vals, 0.28, **kw)
            ax.bar_label(bars, labels=["" if np.isnan(v) else f"{v:.0f}" for v in vals], fontsize=6, rotation=90, padding=2)
        for i, p in enumerate(ORDER):
            if (psd, p, role) not in res:
                ax.text(i, 1, "not at\n20 Myr", ha="center", va="bottom", fontsize=6.5, color="0.5")
        ax.set_title(f"{lab}, q = {q}")
        ax.set_xticks(x)
        ax.set_xticklabels(NAME, rotation=35, fontsize=8)
        ax.grid(alpha=0.2, axis="y")
        ax.margins(y=0.16)
        if c == 0:
            ax.set_ylabel(f"bodies lost (of {n0})")
h = [plt.Rectangle((0, 0), 1, 1, color="0.4"), plt.Rectangle((0, 0), 1, 1, fc="white", ec="0.4", hatch="///"),
     plt.Rectangle((0, 0), 1, 1, fc="0.4", alpha=0.35)]
fig.legend(h, ["Raw (removed from simulation)", "Rayleigh cut", "Disk cut (85-130 AU)"], loc="upper center", ncol=3,
           frameon=False, bbox_to_anchor=(0.5, 0.955))
fig.suptitle("Bodies lost at 20 Myr: raw, Rayleigh cut and 85-130 AU disk cut")
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig("bodies_lost_raw_rayleigh_disk_20Myr_1000TP.png", dpi=130)

lines = ["# Bodies lost at 20 Myr: Raw / Rayleigh cut / Disk cut (85-130 AU)", ""]
for role, (lab, n0) in ROLES.items():
    lines += [f"## {lab} (of {n0})", "", "| planet | q = 2.5 | q = 3.5 | q = 4.2 |", "|---|---|---|---|"]
    for p in ORDER:
        lines.append(f"| {p} | " + " | ".join(
            "{} / {} / {}".format(*res[s, p, role]) if (s, p, role) in res else "-" for s in PSD) + " |")
    lines.append("")
open("bodies_lost_raw_rayleigh_disk_20Myr_1000TP.md", "w").write("\n".join(lines))
print("\n".join(lines))

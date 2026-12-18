"""Fitted late-time slope p (y = A t^p) vs planet mass, from the 20 Myr slope tables
written by fit_lorentzian_late_slopes.py (those curves include the Rayleigh cut).
Output: slope_vs_planet_mass_1000TP_20Myr.png"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D

MASS = {"none": 0.3, "1Mearth": 1, "10Mearth": 10, "25Mearth": 25, "50Mearth": 50,
        "100Mearth": 100, "1Mjup": 317.8, "500Mearth": 500}  # "none" is only a plotting position
PSD = {"PSD2A": (2.5, "#2a78d6"), "PSD2B": (3.5, "#eb6834"), "PSD2C": (4.2, "#2ca06b")}


RAW = ("_raw" if "--raw" in __import__("sys").argv else "_disk" if "--disk" in __import__("sys").argv
       else "_stirred" if "--stirred" in __import__("sys").argv
       else "_unscattered" if "--unscattered" in __import__("sys").argv else "")
# --combined: slopes of the curves that take t <= 1e4 yr from the short (100-yr cadence) runs
# (short_run_included.py writes the tables)
COMB = "_combined" if "--combined" in __import__("sys").argv else ""


def table(suffix):
    rows = [l.strip("| \n").split(" | ") for l in open(f"rms_lorentzian_late_slopes_1000TP_20Myr{suffix}{RAW}{COMB}.md")
            if l.startswith("| PSD2")]
    d = pd.DataFrame(rows, columns=["psd", "planet", "e5", "e6", "i5", "i6"])
    d[["e5", "e6", "i5", "i6"]] = d[["e5", "e6", "i5", "i6"]].astype(float)
    d["mass"] = d["planet"].map(MASS)
    return d.sort_values("mass")


tabs = {"MP": table(""), "TP": table("_TP")}
fig, axes = plt.subplots(2, 2, figsize=(12, 8.5), sharex=True, sharey="row")
for r, (q, qlab) in enumerate((("e", "RMS e"), ("i", "RMS inc"))):
    for c, cut in enumerate(("5", "6")):
        ax = axes[r, c]
        for psd, (_, col) in PSD.items():
            for role, ls, mfc in (("MP", "-", col), ("TP", "--", "white")):
                d = tabs[role][tabs[role].psd == psd]
                none, pl = d[d.planet == "none"], d[d.planet != "none"]
                ax.plot(pl["mass"], pl[q + cut], ls=ls, color=col, marker="o", ms=5, mfc=mfc)
                ax.plot(none["mass"], none[q + cut], ls="", color=col, marker="o", ms=5, mfc=mfc)
        ax.set_xscale("log")
        ax.axvline(0.55, color="0.7", lw=0.8, ls=":")
        ax.set_title(f"{qlab} slope, fit from t = 10$^{cut}$ yr")
        ax.grid(alpha=0.2)
        if c == 0: ax.set_ylabel(f"slope p ({qlab})")
        if r == 1: ax.set_xlabel("planet mass (M$_\\oplus$)")
        ax.set_xticks([0.3, 1, 10, 25, 50, 100, 317.8, 500])
        ax.set_xticklabels(["none", "1", "10", "25", "50", "100", "318\n(M$_J$)", "\n\n500"], fontsize=8)
        ax.minorticks_off()
h = [Line2D([], [], color=col, marker="o", label=f"q = {q} ({p})") for p, (q, col) in PSD.items()]
h += [Line2D([], [], color="k", marker="o", label="massive planetesimals"),
      Line2D([], [], color="k", ls="--", marker="o", mfc="white", label="test particles")]
fig.legend(handles=h, loc="upper center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 0.96))
fig.suptitle("Late-time power-law slope vs planet mass (fits to 20 Myr)" + {"": "", "_raw": " - raw, no Rayleigh cut", "_disk": " - disk only, 85 <= a <= 130 AU",
             "_stirred": " - stirred bodies only",
             "_unscattered": " - stirred + unstirred bodies (scattered excluded)"}[RAW]
             + (" - SHORT RUN SIMULATION INCLUDED" if COMB else ""))
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(f"slope_vs_planet_mass_1000TP_20Myr{RAW}{COMB}.png", dpi=130)
print("saved")

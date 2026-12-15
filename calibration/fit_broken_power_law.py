"""One-knee (broken) power-law fit of RMS e and RMS inc vs time:
    y = A (t/t_b)^p1  for t < t_b,   y = A (t/t_b)^p2  for t >= t_b   (continuous at t_b)
Least squares in log-log space on log-spaced time bins, so late snapshots (equally spaced in
time) do not dominate; t_b is found by grid search.

    python fit_broken_power_law.py [--raw | --disk] [--from 1e5]
Default: Rayleigh-cut curves, whole record. Writes broken_power_law_*.png and .md."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

VARIANT = "_raw" if "--raw" in sys.argv else "_disk" if "--disk" in sys.argv else ""
T_MIN = float(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 0.0
TAG = VARIANT + (f"_from1e{np.log10(T_MIN):.0f}" if T_MIN else "")
NOTE = {"": "Rayleigh cut", "_raw": "raw, no cut", "_disk": "disk only, 85-130 AU"}[VARIANT]
NOTE += f", t >= {T_MIN:.0e} yr" if T_MIN else ", whole record"
ORDER = ["none", "1Mearth", "10Mearth", "25Mearth", "50Mearth", "100Mearth", "1Mjup", "500Mearth"]
MASS = [0.3, 1, 10, 25, 50, 100, 317.8, 500]
TEX = ["no planet", "1 M$_\\oplus$", "10 M$_\\oplus$", "25 M$_\\oplus$", "50 M$_\\oplus$", "100 M$_\\oplus$",
       "1 M$_{Jup}$", "500 M$_\\oplus$"]
PSD = {"PSD2A": (2.5, "#2a78d6"), "PSD2B": (3.5, "#eb6834"), "PSD2C": (4.2, "#2ca06b")}
ROLES = {"MP": ("", "#2a78d6"), "TP": ("_TP", "#eb6834")}


def logbin(t, y, n=150):
    lt, ly = np.log10(t), np.log10(y)
    idx = np.digitize(lt, np.linspace(lt.min(), lt.max() + 1e-9, n + 1))
    return (np.array([lt[idx == i].mean() for i in np.unique(idx)]),
            np.array([ly[idx == i].mean() for i in np.unique(idx)]))


def fit(t, y):
    x, z = logbin(t, y)
    best = None
    # at least 0.3 dex of data on each side of the knee
    for xb in np.linspace(x[0] + 0.3, x[-1] - 0.3, 600):
        A = np.column_stack([np.ones_like(x), np.minimum(x - xb, 0), np.maximum(x - xb, 0)])
        c = np.linalg.lstsq(A, z, rcond=None)[0]
        sse = np.sum((A @ c - z) ** 2)
        if best is None or sse < best[0]:
            best = (sse, xb, c)
    sse, xb, (c0, p1, p2) = best
    single = np.sum((np.polyval(np.polyfit(x, z, 1), x) - z) ** 2)
    edge = xb <= x[0] + 0.31 or xb >= x[-1] - 0.31
    return dict(tb=10 ** xb, A=10 ** c0, p1=p1, p2=p2, rms=np.sqrt(sse / len(x)),
                rms1=np.sqrt(single / len(x)), edge=edge)


def model(t, f):
    return f["A"] * (t / f["tb"]) ** np.where(t < f["tb"], f["p1"], f["p2"])


curves = {}
for role, (suf, _) in ROLES.items():
    d = pd.read_csv(f"data/lorentzian_rms_curves_1000TP_20Myr{suf}{VARIANT}.csv")
    d = d[d.time_yr >= T_MIN]
    for (run, q), g in d.groupby(["run", "quantity"]):
        parts = run.split("_")
        curves[parts[4], parts[5], role, q] = (g.time_yr.to_numpy(), g.value.to_numpy())
fits = {k: fit(*v) for k, v in curves.items()}

for q, name, ylab in (("rms_e", "e", "RMS e"), ("rms_inc_deg", "inc", "RMS inc (deg)")):
    fig, axes = plt.subplots(len(ORDER), 3, figsize=(14, 2.7 * len(ORDER)), sharex=True, sharey=True, squeeze=False)
    for r, planet in enumerate(ORDER):
        for c, (psd, (qq, _)) in enumerate(PSD.items()):
            ax = axes[r, c]
            if r == 0:
                ax.set_title(f"q = {qq} ({psd})")
            if c == 0:
                ax.set_ylabel(f"{TEX[r]}\n{ylab}")
            for n, (role, (_, col)) in enumerate(ROLES.items()):
                if (psd, planet, role, q) not in curves:
                    continue
                t, y = curves[psd, planet, role, q]
                f = fits[psd, planet, role, q]
                ax.plot(t, y, color=col, lw=2.5, alpha=0.4)
                ax.plot(t, model(t, f), color="k" if role == "MP" else "0.45", lw=0.9, ls="-" if role == "MP" else "--")
                ax.axvline(f["tb"], color=col, lw=0.8, ls=":")
                ax.text(0.98, 0.04 + 0.09 * (1 - n), f"{role}: p1={f['p1']:.2f}, p2={f['p2']:.2f}, knee {f['tb']:.1e} yr",
                        transform=ax.transAxes, ha="right", fontsize=7, color=col)
            if not ax.lines:
                ax.text(0.5, 0.5, "not at 20 Myr", transform=ax.transAxes, ha="center", color="0.5")
            ax.set_xscale("log")
            ax.set_yscale("log")
            ax.grid(alpha=0.2)
            if r == len(ORDER) - 1:
                ax.set_xlabel("time (yr)")
    h = [Line2D([], [], color=col, lw=3, alpha=0.5, label=f"{role} data") for role, (_, col) in ROLES.items()]
    h += [Line2D([], [], color="k", label="MP fit"), Line2D([], [], color="0.45", ls="--", label="TP fit"),
          Line2D([], [], color="0.3", ls=":", label="knee")]
    fig.legend(handles=h, loc="upper center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 0.985))
    fig.suptitle(f"Broken power-law fit of {ylab} - {NOTE}", y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(f"broken_power_law_rms_{name}{TAG}.png", dpi=110)
    plt.close(fig)

fig, axes = plt.subplots(3, 2, figsize=(12, 10), sharex=True)
for c, (q, ylab) in enumerate((("rms_e", "RMS e"), ("rms_inc_deg", "RMS inc"))):
    for r, (key, lab) in enumerate((("p1", "slope before knee p1"), ("p2", "slope after knee p2"), ("tb", "knee time (yr)"))):
        ax = axes[r, c]
        for psd, (qq, col) in PSD.items():
            for role in ROLES:
                v = [fits[psd, p, role, q][key] if (psd, p, role, q) in fits else np.nan for p in ORDER]
                kw = dict(color=col, marker="o", ms=4, mfc=col if role == "MP" else "white", ls="-" if role == "MP" else "--")
                ax.plot(MASS[1:], v[1:], **kw)
                ax.plot(MASS[0], v[0], **{**kw, "ls": ""})
        ax.set_xscale("log")
        if key == "tb":
            ax.set_yscale("log")
            ax.set_xlabel("planet mass (M$_\\oplus$)")
        ax.set_xticks(MASS)
        ax.set_xticklabels(["none", "1", "10", "25", "50", "100", "318", "\n500"], fontsize=8)
        ax.minorticks_off()
        ax.axvline(0.55, color="0.7", lw=0.8, ls=":")
        ax.set_title(f"{ylab}: {lab}", fontsize=10)
        ax.grid(alpha=0.2)
h = [Line2D([], [], color=col, marker="o", label=f"q = {qq}") for qq, col in PSD.values()]
h += [Line2D([], [], color="k", marker="o", label="MPs"), Line2D([], [], color="k", ls="--", marker="o", mfc="white", label="TPs")]
fig.legend(handles=h, loc="upper center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 0.965))
fig.suptitle(f"Broken power-law parameters vs planet mass - {NOTE}", y=0.99)
fig.tight_layout(rect=(0, 0, 1, 0.935))
fig.savefig(f"broken_power_law_vs_mass{TAG}.png", dpi=130)

lines = [f"# Broken power-law fits ({NOTE})", "", "rms = scatter in dex; 1-law = same for a single power law; * = knee at edge of allowed range", "",
         "| q | planet | body | quantity | p1 | knee (yr) | p2 | rms | 1-law |", "|---|---|---|---|---|---|---|---|---|"]
for psd, (qq, _) in PSD.items():
    for p in ORDER:
        for role in ROLES:
            for q in ("rms_e", "rms_inc_deg"):
                f = fits.get((psd, p, role, q))
                if f:
                    lines.append(f"| {qq} | {p} | {role} | {q[:-4] if q.endswith('_deg') else q} | {f['p1']:.3f} | "
                                 f"{f['tb']:.2e}{'*' if f['edge'] else ''} | {f['p2']:.3f} | {f['rms']:.3f} | {f['rms1']:.3f} |")
open(f"broken_power_law{TAG}.md", "w").write("\n".join(lines) + "\n")
s = pd.DataFrame([dict(q=k[3], **v) for k, v in fits.items()])
print(TAG, len(s), "fits")
print(s.groupby("q")[["p1", "tb", "p2", "rms", "rms1"]].median())
print("edge:", int(s.edge.sum()))

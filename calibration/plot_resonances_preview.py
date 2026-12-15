"""Preview: giant planet, initial disk, and the planet's mean-motion resonances.

    python calibration/plot_resonances_preview.py [config.yaml]

No simulation output is used.  Everything comes from a run config (default: the
1 M_J PSD2A Lorentzian config), so this is a check of the resonance equations
and of where the disk sits relative to them *before* computing anything.

Equations used (planet at a_p, mass ratio mu = M_p / M_star, particle outside)
------------------------------------------------------------------------------
1. Kepler's 3rd law (test particle):          P = 2 pi sqrt(a^3 / (G M_star))
2. p:q mean-motion resonance, defined as      P_particle / P_planet = p / q
   (p > q for a particle exterior to the planet; order = p - q; this is the
   convention where Pluto is in 3:2 with Neptune):
                                               a_res = a_p * (p/q)**(2/3)
   Resonant argument: phi = p*lam_particle - q*lam_planet - (p-q)*varpi.
3. Chaotic zone of the planet (Wisdom 1980; Duncan+1989; Quillen & Faber 2006)
   -- first-order resonances overlap within
                                               da / a_p = 1.3 * mu**(2/7)
   so the outer edge is  a_p * (1 + 1.3 mu^(2/7)).  The resonance count piles
   up toward that edge; beyond it individual resonances are isolated.
4. Hill radius:                                R_H = a_p * (mu/3)**(1/3)
5. Resonance widths (validated against N-body, see below):
   6. coupling  R_res = (G m_p/a_p) f(alpha) e^k cos(phi), f from the full direct+indirect
      disturbing function (numerical Fourier projection)
   7. libration half-width at eccentricity e (pendulum model, e >> mu^(1/3)):
          da/a = sqrt( (16/3) mu |f| e^k / alpha ),  alpha = a_p/a_res
   8. first-order resonance as e -> 0 (second fundamental model): reaches in toward
      the planet by  da/a = (2/3)(81/4)^(1/3) p^(-1/3) (mu |f| / alpha)^(2/3)
   N-body check (rebound, mu=1e-5, 3:2): eq. 7 at e=0.15 -> libration ends at
   1.1-1.2x the predicted half-width, both sides; eq. 8 -> e_max of initially
   circular particles jumps (0.011 -> 0.031) exactly at the predicted edge.
9. Disk a-distribution: Lorentzian in ln a, truncated to [amin, amax], with the
   same parameters as src/utilities/semimajor_axis.py.

    python calibration/plot_resonances_preview.py [config.yaml] [--e 0.05]

Writes calibration/resonances_preview.png and prints a table of resonances.
"""
import argparse
import math
import os
import sys
from fractions import Fraction

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches
import matplotlib.pyplot as plt
import numpy as np
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from src.utilities.semimajor_axis import lorentzian_log_params  # noqa: E402

JM = 9.5479e-4          # Msun per Jupiter mass (same constant as the other plots)
MAX_ORDER = 3           # highest resonance order p - q drawn
MAX_Q = 4               # lowest-denominator resonances only (p:q with q <= MAX_Q)


# ---------------------------------------------------------------- equations
def period_yr(a_au, m_star=1.0):
    """Eq. 1 in yr/AU/Msun units (G = 4 pi^2): P = sqrt(a^3 / M)."""
    return math.sqrt(a_au**3 / m_star)


def a_resonance(a_p, p, q):
    """Eq. 2: semimajor axis where P_particle / P_planet = p / q."""
    return a_p * (p / q) ** (2.0 / 3.0)


def chaotic_zone_edges(a_p, mu):
    """Eq. 3: (inner, outer) edge of the first-order-overlap zone."""
    w = 1.3 * mu ** (2.0 / 7.0)
    return a_p * (1 - w), a_p * (1 + w)


def hill_radius(a_p, mu):
    return a_p * (mu / 3.0) ** (1.0 / 3.0)


def coupling_f(p, q, alpha, e=0.01, n=512):
    """Eq. 6: dimensionless coupling f(alpha) of the p:q term of the disturbing function.

    The planet (circular, a_p) perturbs a massless particle outside it.  With
    R = G m_p [ 1/|r - r_p| - r.r_p / r_p^3 ]   (direct + indirect term),
    the resonant part is  R_res = (G m_p / a_p) f(alpha) e^k cos(phi),
    k = p - q, alpha = a_p / a.  Rather than using Laplace-coefficient
    tables, f is obtained by Fourier-projecting R onto cos(p lam - q lam_p)
    (varpi = 0, trapezoid rule, spectrally accurate for this periodic,
    analytic integrand) at small e and dividing by e^k.
    """
    k = p - q
    lam = 2 * np.pi * np.arange(n) / n                      # particle mean longitude (= M, varpi = 0)
    E = lam.copy()
    for _ in range(30):                                     # Kepler: E - e sin E = M
        E -= (E - e * np.sin(E) - lam) / (1 - e * np.cos(E))
    r = 1 - e * np.cos(E)                                   # a = 1
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    x, y = (r * np.cos(nu))[:, None], (r * np.sin(nu))[:, None]
    lp = lam[None, :]                                       # planet mean longitude
    xp, yp = alpha * np.cos(lp), alpha * np.sin(lp)
    R = 1 / np.hypot(x - xp, y - yp) - (x * xp + y * yp) / alpha**3
    c = 2.0 / n**2 * np.sum(R * np.cos(p * lam[:, None] - q * lp))
    return c * alpha / e**k                                 # (G m_p/a_p) = 1/alpha in a = 1 units


def width_pendulum(a_res, p, q, mu, e, f):
    """Eq. 7: half-width (AU) of the libration zone about a_res at eccentricity e.

    Pendulum model (Murray & Dermott sec. 8.7): phi'' = (3 p^2 C / a^2) sin(phi),
    C = (G m_p/a_p) f e^k, separatrix phi'_max = 2 sqrt(3 p^2 |C|)/a, and
    phi' = p n - q n_p  ->  delta a = (2/3) a phi'/(p n):

        (delta a / a)_max = sqrt( (16/3) mu |f| e^k / alpha )

    Valid for e >> mu^(1/3) (outside that, use eq. 8).  Symmetric about a_res.
    """
    alpha = (q / p) ** (2.0 / 3.0)
    return a_res * math.sqrt(16.0 / 3.0 * mu * abs(f) * e ** (p - q) / alpha)


def width_lowe_first_order(a_res, p, q, mu, f):
    """Eq. 8: first-order resonance at e -> 0 (second fundamental model).

    H = D G - A G^2 + B sqrt(G) cos(phi), G = L e^2/2,  D = p n - q n_p,
    A = 3 p^2 n / (2 L), B = eps sqrt(2/L), eps = (G m_p/a_p) f.
    The separatrix first exists for  D^3 > (27/4) A B^2, i.e. the resonance
    reaches in to

        (delta a / a) = (2/3) (81/4)^(1/3) p^(-1/3) (mu |f| / alpha)^(2/3)

    below a_res (toward the planet).  Scales as mu^(2/3), not mu^(1/2).
    Returns AU; only meaningful for k = p - q = 1.
    """
    alpha = (q / p) ** (2.0 / 3.0)
    return a_res * (2 / 3) * (81 / 4) ** (1 / 3) * p ** (-1 / 3) * (mu * abs(f) / alpha) ** (2 / 3)


def resonance_list(a_p, a_lo, a_hi):
    """All reduced p:q (q<=MAX_Q, order<=MAX_ORDER, p>q) with a_res in [a_lo, a_hi]."""
    out = []
    for q in range(1, MAX_Q + 1):
        for order in range(1, MAX_ORDER + 1):
            p = q + order
            if Fraction(p, q).denominator != q:   # skip unreduced (e.g. 4:2)
                continue
            a = a_resonance(a_p, p, q)
            if a_lo <= a <= a_hi:
                out.append((p, q, order, a))
    return sorted(out, key=lambda r: r[3])


def lorentzian_pdf(a, disk):
    """Normalised truncated pdf in a (AU^-1) of the log-space Lorentzian."""
    ln_mu, g = lorentzian_log_params(disk["a_center"], disk["a_sigma"])
    cdf = lambda x: np.arctan((np.log(x) - ln_mu) / g)
    norm = cdf(disk["amax"]) - cdf(disk["amin"])
    pdf = g / (np.pi * ((np.log(a) - ln_mu) ** 2 + g**2)) / a / (norm / np.pi)
    return np.where((a >= disk["amin"]) & (a <= disk["amax"]), pdf, 0.0)


# -------------------------------------------------------------- sanity checks
def self_check():
    """Verify the resonance formula against Kepler's law and a known system."""
    # (a) period ratio from independent Kepler periods must equal p/q
    for p, q in [(2, 1), (3, 2), (5, 3), (3, 1), (7, 4)]:
        a_p = 30.07
        ratio = period_yr(a_resonance(a_p, p, q)) / period_yr(a_p)
        assert abs(ratio - p / q) < 1e-12, (p, q, ratio)
    # (b) Neptune (30.07 AU): Pluto 3:2 ~ 39.4 AU, 2:1 "twotinos" ~ 47.7 AU
    assert abs(a_resonance(30.07, 3, 2) - 39.4) < 0.1
    assert abs(a_resonance(30.07, 2, 1) - 47.7) < 0.1
    # (c) Jupiter (5.204 AU): Hecuba-gap 2:1 ~ 3.28 is an *interior* res, i.e.
    #     p:q = 1:2 here -> exterior formula with p<q gives the same expression
    assert abs(a_resonance(5.204, 1, 2) - 3.27) < 0.02
    print("self-check OK: period ratio = p/q; Neptune 3:2 = 39.4, 2:1 = 47.7 AU; "
          "Jupiter interior 2:1 = 3.28 AU")


# ------------------------------------------------------------- run overlay
def find_run(cfg, name=None):
    """Locate outputs/<run>/<run>.bin and read initial + final semimajor axes (AU).

    Bodies are named GP / MP_n / TP_n in the archive.  a is the osculating
    heliocentric semimajor axis of the first and last snapshots; unbound or
    NaN orbits (a <= 0) are dropped and counted.
    """
    sim_name = cfg.get("simulation", {}).get("name", "")
    for cand in ([name] if name else [sim_name, sim_name.replace("_1000TP", "")]):
        d = os.path.join(ROOT, "outputs", cand)
        if cand and os.path.exists(os.path.join(d, f"{cand}.bin")):
            break
    else:
        print(f"\n(no run output found for {name or sim_name}; skipping overlay)")
        return None
    import rebound
    sa = rebound.Simulationarchive(os.path.join(d, f"{cand}.bin"))
    out = {"name": cand, "dir": d, "t0": sa[0].t, "t1": sa[-1].t}
    rc = yaml.safe_load(open(os.path.join(d, "config.yaml")))
    out["slope"] = rc["massive_planetesimals"]["distribution"].get("slope")      # not stored in the archive
    out["model"] = rc["massive_planetesimals"]["distribution"].get("path", "").split("/")[-2:-1]
    # Title quantities come from the archive itself (first snapshot), then are cross-checked
    # against config.yaml and distribution.csv; a mismatch aborts rather than mislabel a figure.
    first = sa[0]
    ME_MSUN, JM_MSUN = 3.00348959632e-6, JM
    gp0 = [pt for pt in first.particles[1:] if pt.name == "GP"][0]
    mp_m = {int(pt.name.split("_")[1]): pt.m for pt in first.particles[1:] if (pt.name or "").startswith("MP_")}
    out["gp_mass_earth"] = gp0.m / ME_MSUN
    out["gp_mass_jup"] = gp0.m / JM_MSUN
    out["disk_mass_earth"] = sum(mp_m.values()) / ME_MSUN
    out["n_mp"] = len(mp_m)
    cfg_gp = rc["giant_planet"]["mass_jupiter"] * JM_MSUN
    assert abs(gp0.m / cfg_gp - 1) < 1e-3, f"{cand}: archive GP mass {gp0.m} != config {cfg_gp}"
    csv_path = os.path.join(d, "distribution.csv")
    if os.path.exists(csv_path):
        import pandas as pd
        csv = pd.read_csv(csv_path).set_index("particle_id")["mass_solar"]
        assert all(abs(m / csv[i] - 1) < 1e-9 for i, m in mp_m.items()), f"{cand}: archive MP masses != distribution.csv"
    assert (out["model"] and out["model"][0].split("_")[-1] in cand) or not out["model"], \
        f"{cand}: config model {out['model']} does not match run name"
    for key, sim in (("init", sa[0]), ("final", sa[-1])):
        star = sim.particles[0]
        for kind in ("MP", "TP"):
            a = np.array([pt.orbit(primary=star).a for pt in sim.particles[1:]
                          if (pt.name or "").startswith(kind + "_")])
            out[(key, kind)] = a
        gp = [pt for pt in sim.particles[1:] if pt.name == "GP"][0]
        out[(key, "GP")] = gp.orbit(primary=star).a
    print(f"\nrun overlay: {cand}  (t = {out['t0']:.0f} -> {out['t1']:.3g} yr), "
          f"{len(out[('init', 'MP')])} MP, {len(out[('init', 'TP')])} TP; "
          f"planet a: {out[('init', 'GP')]:.3f} -> {out[('final', 'GP')]:.3f} AU")
    return out


# ------------------------------------------------------------------- plotting
def main():
    self_check()
    ap = argparse.ArgumentParser()
    ap.add_argument("config", nargs="?", default=os.path.join(
        ROOT, "config", "SS_800MP_1000TP_10Myr_PSD2A_1Mjup_lorentzian.yaml"))
    ap.add_argument("--e", type=float, default=0.05,
                    help="reference eccentricity for the drawn libration widths (eq. 7)")
    ap.add_argument("--run", default=None,
                    help="outputs/<run> to overlay actual semimajor axes from (default: the config's "
                         "simulation name, else the same name without '_1000TP', if its .bin exists)")
    ap.add_argument("--out", default=os.path.join(HERE, "resonances_preview.png"),
                    help="output png path")
    ap.add_argument("--no-run", action="store_true", help="skip the run overlay")
    args = ap.parse_args()
    cfg_path, e_ref = args.config, args.e
    cfg = yaml.safe_load(open(cfg_path))
    run = None if args.no_run else find_run(cfg, args.run)
    if run is not None:                      # use the run's frozen config so planet/disk match the data
        cfg_path = os.path.join(run["dir"], "config.yaml")
        cfg = yaml.safe_load(open(cfg_path))
    disk, gp = cfg["disk"], cfg["giant_planet"]
    m_star = cfg.get("star", {}).get("mass", 1.0)
    a_p = float(gp["a"])
    mu = gp["mass_jupiter"] * JM / m_star
    cz_in, cz_out = chaotic_zone_edges(a_p, mu)
    rh = hill_radius(a_p, mu)

    res = resonance_list(a_p, a_p * 1.02, 135.0)
    print(f"\nconfig: {os.path.basename(cfg_path)}")
    print(f"planet a = {a_p:.4f} AU, mu = {mu:.3e}, R_Hill = {rh:.3f} AU, "
          f"P = {period_yr(a_p, m_star):.1f} yr")
    print(f"chaotic zone (1.3 mu^2/7): {cz_in:.2f} - {cz_out:.2f} AU")
    print(f"disk: a in [{disk['amin']}, {disk['amax']}] AU, center {disk['a_center']}, "
          f"sigma {disk['a_sigma']}")
    E_TAB = (0.01, 0.05, 0.1)
    print(f"\nmu^(1/3) = {mu ** (1 / 3):.3f}: eq. 7 is only trustworthy for e >> this; below it the "
          "true width lies between eq. 8 and eq. 7 (treat e < mu^(1/3) columns as upper-end estimates)")
    print("\nhalf-widths in AU: eq. 7 (pendulum) at the listed e; 'e->0 reach' is eq. 8 (1st order only,"
          " extends inward from a_res)")
    print(f"{'p:q':>5} {'ord':>3} {'a_res':>8} {'f':>7} {'e->0 reach':>11} "
          + " ".join(f"{'e=' + str(e):>8}" for e in E_TAB) + f" {'overlaps disk (e=' + str(e_ref) + ')':>24}")
    for p, q, o, a in res:
        f = coupling_f(p, q, (q / p) ** (2 / 3))
        reach = width_lowe_first_order(a, p, q, mu, f) if o == 1 else float("nan")
        w = [width_pendulum(a, p, q, mu, e, f) for e in E_TAB]
        w_ref = width_pendulum(a, p, q, mu, e_ref, f)
        hit = (a + w_ref >= disk["amin"]) and (a - w_ref <= disk["amax"])
        print(f"{p:>3}:{q:<1} {o:>3} {a:>8.3f} {f:>7.3f} {reach:>11.3f} "
              + " ".join(f"{x:>8.3f}" for x in w) + f" {'YES' if hit else '':>24}")

    INK, MUTED, GRID = "#1f2328", "#656d76", "#e4e7eb"
    PLANET, DISK, CZ, RES = "#d1432b", "#2a6fdb", "#f2b134", "#8a4fd6"
    style = {1: "-", 2: "--", 3: ":"}

    fig, axes = plt.subplots(2, 1, figsize=(10, 8), dpi=200)
    views = [("Overview   ($a_{res} = a_p\\,(p/q)^{2/3}$, exterior mean-motion resonances)", a_p - 15, 135.0, False),
             (f"Zoom on the disk ({disk['amin']:g}-{disk['amax']:g} AU)",
              disk["amin"] - 3, disk["amax"] + 3, True)]

    for ax, (title, lo, hi, zoom) in zip(axes, views):
        a = np.linspace(lo, hi, 6000)
        dens = lorentzian_pdf(a, disk)
        dens_n = dens / dens.max()
        ax.fill_between(a, dens_n, color=DISK, alpha=0.25, lw=0)
        ax.plot(a, dens_n, color=DISK, lw=1.6, label="disk initial a-distribution")
        ax.axvspan(max(cz_in, lo), min(cz_out, hi), color=CZ, alpha=0.25, lw=0,
                   label=f"chaotic zone, 1.3 $\\mu^{{2/7}}$ ({cz_in:.1f}-{cz_out:.1f} AU)")
        ax.axvline(a_p, color=PLANET, lw=2.2, label=f"giant planet, a = {a_p:.2f} AU")
        ax.axvspan(a_p - rh, a_p + rh, color=PLANET, alpha=0.18, lw=0)
        if run is not None:
            norm = dens.max() if dens.max() > 0 else 1.0
            edges = np.linspace(lo, hi, 81 if zoom else 111)
            for kind, col, lw_ in (("MP", "#1b1f24", 1.3), ("TP", "#2c9c69", 1.3)):
                for key, ls_, alpha_ in (("init", "-", 0.45), ("final", "-", 1.0)):
                    arr = run[(key, kind)]
                    if len(arr) == 0:
                        continue
                    cnt, _ = np.histogram(arr, edges)
                    # same normalisation as the analytic curve: pdf over *all* bodies, / peak of pdf
                    y = cnt / (len(arr) * np.diff(edges)) / norm
                    ax.stairs(y, edges, color=col, lw=lw_, alpha=alpha_, ls=ls_ if key == "final" else "--")
            ga = run[("final", "GP")]
            if abs(ga - a_p) > 0.01:
                ax.axvline(ga, color=PLANET, lw=1.4, ls="--")
        ax.axvspan(disk["amin"], disk["amax"], ymin=0, ymax=0.03, color=DISK, alpha=0.9, lw=0)

        for p, q, o, ares in resonance_list(a_p, lo - 40, hi + 40):
            f = coupling_f(p, q, (q / p) ** (2 / 3))
            w = width_pendulum(ares, p, q, mu, e_ref, f)
            ax.axvspan(ares - w, ares + w, color=RES, alpha=0.22, lw=0)
            if o == 1:
                ax.axvspan(ares - width_lowe_first_order(ares, p, q, mu, f), ares,
                           color=RES, alpha=0.40, lw=0)
            if not lo <= ares <= hi:
                continue
            ax.axvline(ares, color=MUTED, ls=style[o], lw=1.1, alpha=0.9)
            ax.text(ares, 1.03, f"{p}:{q}", rotation=90, ha="center", va="bottom",
                    fontsize=8 if not zoom else 9, color=INK)
        ax.set_xlim(lo, hi)
        ax.set_ylim(0, 1.18)
        ax.set_yticks([0, 0.5, 1.0])
        ax.set_ylabel("disk density (norm. to analytic peak)", color=INK)
        ax.set_title(title, loc="left", fontsize=11, color=INK, pad=22)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color(MUTED)
        ax.tick_params(colors=MUTED)
    axes[1].set_xlabel("Semimajor axis (AU)", color=INK)

    h, l = axes[0].get_legend_handles_labels()
    from matplotlib.lines import Line2D
    for o, nm in [(1, "1st order (p-q=1)"), (2, "2nd order"), (3, "3rd order")]:
        h.append(Line2D([], [], color=MUTED, ls=style[o], lw=1.2))
        l.append(f"resonance, {nm}")
    h += [matplotlib.patches.Patch(color=PLANET, alpha=0.18),
          matplotlib.patches.Patch(color=RES, alpha=0.22), matplotlib.patches.Patch(color=RES, alpha=0.40)]
    l += [f"planet Hill radius (salmon band, $\\pm${rh:.2f} AU)",
          f"libration width at e = {e_ref:g} (eq. 7)", "1st-order reach as e$\\to$0 (eq. 8)"]
    if run is not None:
        h += [Line2D([], [], color="#1b1f24", lw=1.3, ls="--", alpha=0.45), Line2D([], [], color="#1b1f24", lw=1.3)]
        l += [f"run bodies, initial (t = {run['t0']:.0f} yr)", f"run bodies, final (t = {run['t1']:.3g} yr)"]
        if abs(run[("final", "GP")] - a_p) > 0.01:
            h.append(Line2D([], [], color=PLANET, lw=1.4, ls="--"))
            l.append(f"planet, final a = {run[('final', 'GP')]:.2f} AU")
    fig.legend(h, l, fontsize=8.5, frameon=False, loc="lower center", ncol=3)
    if run is not None:
        gpm = run["gp_mass_earth"]
        gp_txt = (f"{gpm:.3g} M$_\\oplus$ ({run['gp_mass_jup']:.3g} M$_J$)")
        fig.suptitle(f"{run['name']}\n"
                     f"giant planet {gp_txt}  |  size-distribution slope q = {run['slope']:g}  |  "
                     f"disk mass = {run['disk_mass_earth']:.3g} M$_\\oplus$ ({run['n_mp']} MP)",
                     fontsize=11.5, color=INK, x=0.07, ha="left")
    else:
        gm_e = gp["mass_jupiter"] * JM / 3.00346e-6
        fig.suptitle(f"Giant planet ({gm_e:.3g} M$_\\oplus$ = {gp['mass_jupiter']:.3g} M$_J$), "
                     f"disk and exterior resonances (preview, no run overlay)",
                     fontsize=12, color=INK, x=0.07, ha="left")
    fig.tight_layout(rect=(0, 0.12, 1, 0.97))
    out = args.out
    fig.savefig(out)
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()

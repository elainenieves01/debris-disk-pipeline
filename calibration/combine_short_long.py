"""
combine_short_long.py

RMS e / RMS inc overlays of the 20 Myr 1000TP Lorentzian runs with the early times taken
from the short runs (snapshot every 100 yr up to 1e4 yr) and everything after 1e4 yr from
the saved curves of the long runs. The existing curves and figures are not touched: every
output file name gets "_combined".

    python combine_short_long.py            # build the curves, check the overlap, plot
    python combine_short_long.py --plot     # plot only, from the combined curves

Needs the external drive (archive_10kyr/ and archive_20Myr/) unless --plot.
Writes: data/lorentzian_rms_curves_1000TP_20Myr*_combined.csv and rms_*_combined*.png
"""

import subprocess
import sys
import warnings
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "src" / "utilities"))
sys.path.insert(0, str(HERE.parent / "src" / "config_io"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

DRIVE = Path("/Volumes/DebrisDiskDrive")
T_JOIN = 1e4  # short runs up to here (inclusive), long runs after
DATA = HERE / "data"
QUANTITIES = ("rms_e", "rms_inc_deg")
# setups whose long run was made on the work computer: only the rerun there ("_wc") matches it
WORK_COMPUTER = {f"PSD2{m}_{p}" for m in "ABC" for p in ("100Mearth", "500Mearth", "1Mjup")}
CUTS = ("", "_raw", "_disk")          # Rayleigh cut, no cut, 85 <= a <= 130 AU
ROLES = ("", "_TP")                   # massive planetesimals, test particles


def csv_path(role, cut, combined=False):
    return DATA / f"lorentzian_rms_curves_1000TP_20Myr{role}{cut}{'_combined' if combined else ''}.csv"


def elements(sim):
    """name, mass, e, inc (deg), a of every planetesimal and test particle of one snapshot."""
    n = sim.N
    xyz, vel, m = np.zeros((n, 3)), np.zeros((n, 3)), np.zeros(n)
    sim.serialize_particle_data(xyz=xyz, vxvyvz=vel, m=m)
    names = np.array([sim.particles[i].name for i in range(n)])
    first = 2 if names[1] == "GP" else 1  # skip star and planet
    r, v, mass = xyz[first:] - xyz[0], vel[first:] - vel[0], m[first:]
    h = np.cross(r, v)
    mu = sim.G * (m[0] + mass)
    dist = np.linalg.norm(r, axis=1)
    ecc = np.linalg.norm(np.cross(v, h) / mu[:, None] - r / dist[:, None], axis=1)
    inc = np.degrees(np.arccos(np.clip(h[:, 2] / np.linalg.norm(h, axis=1), -1, 1)))
    a = 1.0 / (2.0 / dist - np.sum(v ** 2, axis=1) / mu)
    return names[first:], mass, ecc, inc, a


def short_curves(run):
    """{(role, cut): {quantity: (t, y)}} of one setup, from its short run."""
    import rebound
    from rayleigh_cut import cut_nsigma_from_config, rayleigh_outlier_cut

    setup = run[len("SS_800MP_1000TP_10Myr_"):-len("_lorentzian")]
    name = f"SS_800MP_1000TP_{setup}_lorentzian_10kyr_dt100" + ("_wc" if setup in WORK_COMPUTER else "")
    config = yaml.safe_load((HERE.parent / "outputs" / run / "config.yaml").read_text())

    # the Rayleigh cut is decided at the LAST snapshot of the long run, as in the saved curves
    last = rebound.Simulationarchive(str(DRIVE / "archive_20Myr" / run / f"{run}.bin"))[-1]
    names, mass, ecc, _, _ = elements(last)
    excluded = {}
    for role, sel in (("", mass > 0), ("_TP", mass == 0)):
        keep = rayleigh_outlier_cut(ecc[sel], float(config["disk"]["emax"]),
                                    cut_nsigma_from_config(config))["keep"]
        excluded[role] = names[sel][~keep]

    archive = rebound.Simulationarchive(str(DRIVE / "archive_10kyr" / name / f"{name}.bin"))
    rows = {(role, cut): [] for role in ROLES for cut in CUTS}
    times = []
    for i in range(len(archive)):
        sim = archive[i]
        times.append(sim.t)
        names, mass, ecc, inc, a = elements(sim)
        for role, is_role in (("", mass > 0), ("_TP", mass == 0)):
            for cut in CUTS:
                sel = is_role.copy()
                if cut == "":
                    sel &= ~np.isin(names, excluded[role])
                elif cut == "_disk":
                    sel &= (a >= 85.0) & (a <= 130.0)
                rows[role, cut].append((np.sqrt(np.mean(ecc[sel] ** 2)), np.sqrt(np.mean(inc[sel] ** 2))))
    t = np.array(times)
    return {key: {q: (t, np.array(v)[:, j]) for j, q in enumerate(QUANTITIES)} for key, v in rows.items()}


def build():
    runs = sorted(pd.read_csv(csv_path("", ""), usecols=["run"])["run"].unique())
    short = {}
    for run in runs:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            short[run] = short_curves(run)
        print(f"read {run}", flush=True)

    worst_overall = 0.0
    for role in ROLES:
        for cut in CUTS:
            long = pd.read_csv(csv_path(role, cut))
            parts, worst, where = [], 0.0, ""
            for run in runs:
                for q in QUANTITIES:
                    t, y = short[run][role, cut][q]
                    ok = (t > 0) & (t <= T_JOIN + 1) & np.isfinite(y) & (y > 0)
                    old = long[(long["run"] == run) & (long["quantity"] == q)]
                    # the two must agree at the shared times (1000, 2000, ... yr)
                    shared = old[old["time_yr"] <= T_JOIN + 1]
                    mine = np.interp(shared["time_yr"], t[ok], y[ok])
                    diff = np.max(np.abs(mine / shared["value"].to_numpy() - 1))
                    if diff > worst:
                        worst, where = diff, f"{run} {q}"
                    parts.append(pd.DataFrame({"run": run, "quantity": q, "time_yr": t[ok], "value": y[ok]}))
                    parts.append(old[old["time_yr"] > T_JOIN + 1])
            pd.concat(parts).to_csv(csv_path(role, cut, True), index=False)
            worst_overall = max(worst_overall, worst)
            print(f"overlap {role or '_MP'}{cut or '_rayleigh'}: largest relative difference {worst:.1e} {where}",
                  flush=True)
    print(f"largest relative difference overall: {worst_overall:.1e}")


def plot_one(role, cut, fit_min):
    """Run the two overlay scripts, unchanged, on one combined curve file."""
    sys.argv = [str(HERE / "plot_lorentzian_rms_e_overlay.py"), "1000TP", "--tmax", "2e7", "--cached",
                "--fit-min", fit_min] + (["--tp"] if role else []) + ([f"--{cut[1:]}"] if cut else [])
    import plot_lorentzian_rms_e_overlay as e_overlay

    e_overlay.CURVES_CSV = csv_path(role, cut, True)
    e_overlay.ROLE_TAG += "_combined"
    curves = pd.read_csv(e_overlay.CURVES_CSV)
    at_join = curves[np.isclose(curves["time_yr"], T_JOIN)]
    quarter = e_overlay.add_quarter_slope
    current = {"quantity": "rms_e"}
    # keep the slope-1/4 reference line anchored to the curves at 1e4 yr, not at their first point
    e_overlay.add_quarter_slope = lambda ax, y0, t_end=1e7: quarter(
        ax, 0.5 * at_join[at_join["quantity"] == current["quantity"]]["value"].min(), t_end=t_end)
    e_overlay.main()
    current["quantity"] = "rms_inc_deg"
    import plot_lorentzian_rms_inc_overlay as inc_overlay

    inc_overlay.main()


if __name__ == "__main__":
    if "--one" in sys.argv:
        i = sys.argv.index("--one")
        role, cut, fit_min = (x.strip("=") for x in sys.argv[i + 1:i + 4])
        plot_one(role, cut, fit_min)
    else:
        if "--plot" not in sys.argv:
            build()
        for role in ROLES:
            for cut in CUTS:
                for fit_min in ("1e5", "1e6"):
                    subprocess.run([sys.executable, __file__, "--one", f"={role}", f"={cut}", f"={fit_min}"],
                                   check=True, stdout=subprocess.DEVNULL)
                    print(f"plotted {role or '_MP'}{cut or '_rayleigh'} fit from {fit_min}", flush=True)

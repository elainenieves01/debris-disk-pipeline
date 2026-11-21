"""GENGA <-> pipeline bridge.

Step 1 of GENGA support (see docs/GENGA.md):

    prepare   config.yaml -> outputs/genga/<name>/{initial.dat, param.dat, id_map.csv}
              (same initial conditions as the REBOUND run: it calls
              run_simulation.build_simulation with the same seed)
    convert   GENGA Out<name>_<step>.dat files -> REBOUND SimulationArchive
              (<name>.bin) with the pipeline's particle names, so the existing
              plotting/report/rayleigh-cut scripts work unchanged.

Usage:
    python src/genga/genga_io.py prepare config/genga/<cfg>.yaml [--out DIR]
    python src/genga/genga_io.py convert DIR [--archive PATH] [--keep-unbound]

UNITS. GENGA uses G=1, Msun, AU, and the time unit day' = day/k with
k = 0.01720209895 (Gaussian). REBOUND here uses (yr, AU, Msun) with G taken
from SI constants, so G_reb is NOT exactly 4 pi^2 (a 1 AU circular orbit has
P = 1.0000189 yr). Both are G=1 systems once expressed in code units
(1 code time = 1/sqrt(G_reb) yr in REBOUND, 1 day' in GENGA), so we convert
through sqrt(G_reb) and the dynamics are identical:

    v_genga [AU/day'] = v_rebound [AU/yr] / sqrt(G_reb)
    dt [days]         = dt [yr] * sqrt(G_reb) / k

GENGA's output time column is in Julian years of 365.25 days (verified on the
GPU machine: 2000 steps of 6 d wrote t = 32.8542 = 12000/365.25), so
t_code = t_out * 365.25 * k and t_REBOUND[yr] = t_code / sqrt(G_reb).
"""

import argparse
import copy
import csv
import os
import re
import sys
from pathlib import Path

import numpy as np

K_GAUSS = 0.01720209895
TWO_PI = 2.0 * np.pi
GENGA_YEAR_DAYS = 365.25  # length of the "year" in GENGA's output time column

# GENGA refuses an output format without the spin columns (needed for restart).
OUT_COLUMNS = ("t", "i", "m", "r", "x", "y", "z", "vx", "vy", "vz", "Sx", "Sy", "Sz")
IN_COLUMNS = ("i", "m", "r", "x", "y", "z", "vx", "vy", "vz")

_SRC = Path(__file__).resolve().parent.parent

# REBOUND 5.0.0 keeps C pointers into the Python name strings (see
# src/utilities/archive_names.py), so every name given to sim.add must stay
# alive for the life of the process or freed memory gets reused for another name.
_NAME_KEEPALIVE = {}


def _keep(name):
    return _NAME_KEEPALIVE.setdefault(name, name)


# --------------------------------------------------------------------------
# REBOUND state <-> GENGA rows (pure functions, unit-tested)
# --------------------------------------------------------------------------

def rebound_sqrt_g():
    """sqrt(G) of REBOUND's (yr, AU, Msun) unit system."""
    import rebound
    sim = rebound.Simulation()
    sim.units = ("yr", "AU", "Msun")
    return float(np.sqrt(sim.G))


def sim_to_rows(sim, radius_au):
    """Heliocentric GENGA rows for every non-star particle of a REBOUND sim.

    Returns (rows, names): rows is (N-1, 9) in IN_COLUMNS order, GENGA index
    i = 0..N-2 following particle order; names[i] is the pipeline name.
    """
    star = sim.particles[0]
    sg = float(np.sqrt(sim.G))
    rows, names = [], []
    for idx in range(1, sim.N):
        p = sim.particles[idx]
        rows.append([
            idx - 1, p.m, radius_au,
            p.x - star.x, p.y - star.y, p.z - star.z,
            (p.vx - star.vx) / sg,
            (p.vy - star.vy) / sg,
            (p.vz - star.vz) / sg,
        ])
        names.append(p.name)
    return np.array(rows, dtype=float), names


def rows_to_rebound_vel(v_genga):
    """GENGA velocity (AU/day') -> REBOUND velocity (AU/yr)."""
    return np.asarray(v_genga) * rebound_sqrt_g()


# --------------------------------------------------------------------------
# prepare
# --------------------------------------------------------------------------

def _fmt(x):
    return f"{x:.17e}"


def write_initial_dat(path, rows):
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(f"{int(r[0])} " + " ".join(_fmt(v) for v in r[1:]) + "\n")


def build_param_text(config, name, rows, genga_cfg):
    integ = config["integration"]
    dt_yr = integ.get("dt_yr")
    if dt_yr is None:
        raise ValueError("GENGA export needs integration.dt_yr (manual timestep, years)")
    dt_yr = float(dt_yr)
    maxtime = float(integ["maxtime"])
    out_every_yr = float(integ["time_step"])

    steps = int(round(maxtime / dt_yr))
    out_interval = int(round(out_every_yr / dt_yr))
    if abs(steps * dt_yr - maxtime) > 1e-9 * maxtime:
        raise ValueError("integration.maxtime must be a multiple of dt_yr for GENGA")
    if abs(out_interval * dt_yr - out_every_yr) > 1e-9 * out_every_yr:
        raise ValueError("integration.time_step must be a multiple of dt_yr for GENGA")

    masses = rows[:, 1]
    positive = masses[masses > 0]
    # Everything lighter than this is a test particle (mode 1: feels the big
    # bodies, does not act on anything) -- matches REBOUND's N_active split.
    min_mass = float(positive.min()) / 2.0 if len(positive) else 1e-30

    lines = [
        f"Time step in days = {dt_yr * rebound_sqrt_g() / K_GAUSS:.17g}",
        f"Integration steps = {steps}",
        f"Output name = {name}",
        "Energy output interval = " + str(out_interval),
        f"Coordinates output interval = {out_interval}",
        "Number of outputs per interval = 1",
        "Use output binary files = 0",
        "Output file Format: << " + " ".join(OUT_COLUMNS) + " >>",
        "FormatS = 0",
        "FormatT = 0",
        "FormatP = 1",
        "FormatO = 0",
        "Input file = initial.dat",
        "Input file Format: << " + " ".join(IN_COLUMNS) + " >>",
        f"Central Mass = {float(config['star']['mass'])!r}",
        f"Order of integrator = {int(genga_cfg.get('order', 2))}",
        f"Outer truncation radius = {float(integ['exit_max_distance'])!r}",
        f"Inner truncation radius = {float(genga_cfg.get('inner_truncation_au', 1.0))!r}",
        "Use Test Particles = 1",
        f"Particle Minimum Mass = {min_mass!r}",
        "Restart timestep = 0",
    ]
    return "\n".join(lines) + "\n"


def prepare(config_path, out_dir=None):
    sys.path.insert(0, str(_SRC / "config_io"))
    sys.path.insert(0, str(_SRC / "simulation"))
    from config_utils import read_config
    import run_simulation as rs

    config = read_config(config_path)
    name = config["simulation"]["name"]
    genga_cfg = config.get("genga") or {}

    # Build fresh initial conditions: never restore from an old dump_data.json.
    out = Path(out_dir) if out_dir else Path(config["simulation"]["output_dir"]) / "genga" / name
    out.mkdir(parents=True, exist_ok=True)

    # build_simulation also writes distribution.csv/figures under
    # <output_dir>/<name>/: point that at the GENGA folder so the REBOUND run's
    # own directory is never touched.
    cfg = copy.deepcopy(config)
    cfg["simulation"]["dump"] = False
    cfg["simulation"]["output_dir"] = str(out / "ic_diagnostics")
    sim = rs.build_simulation(cfg)

    rows, names = sim_to_rows(sim, float(genga_cfg.get("particle_radius_au", 1e-10)))
    write_initial_dat(out / "initial.dat", rows)
    (out / "param.dat").write_text(build_param_text(config, name, rows, genga_cfg))
    with open(out / "id_map.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["i", "name", "m_Msun"])
        for r, n in zip(rows, names):
            w.writerow([int(r[0]), n, repr(float(r[1]))])
    # Provenance: the exact REBOUND ICs the GENGA run started from.
    sim.save_to_file(str(out / "initial_rebound.bin"), delete_file=True)
    print(f"Wrote GENGA inputs for {len(rows)} bodies to {out}")
    return out


# --------------------------------------------------------------------------
# convert
# --------------------------------------------------------------------------

_OUT_RE = re.compile(r"^Out(?P<name>.+)_(?P<step>\d+)\.dat$")


def list_out_files(run_dir, name):
    """Out<name>_<step>.dat files in step order."""
    found = []
    for p in Path(run_dir).iterdir():
        m = _OUT_RE.match(p.name)
        if m and m.group("name") == name:
            found.append((int(m.group("step")), p))
    return [p for _, p in sorted(found)]


def read_out_file(path):
    """One GENGA text output file -> dict with t and arrays keyed by column."""
    data = np.atleast_2d(np.loadtxt(path))
    if data.size == 0:
        return {c: np.empty(0) for c in OUT_COLUMNS}
    if data.shape[1] != len(OUT_COLUMNS):
        raise ValueError(
            f"{path}: {data.shape[1]} columns, expected {len(OUT_COLUMNS)} "
            f"({' '.join(OUT_COLUMNS)}); was param.dat's Output file Format changed?"
        )
    return {c: data[:, k] for k, c in enumerate(OUT_COLUMNS)}


def read_id_map(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {int(r["i"]): r["name"] for r in csv.DictReader(f)}


def convert(run_dir, archive=None, drop_unbound=True, time_scale=1.0):
    """GENGA Out files -> REBOUND SimulationArchive. Returns snapshot count."""
    import rebound

    run_dir = Path(run_dir)
    param = (run_dir / "param.dat").read_text()
    name = re.search(r"^Output name\s*=\s*(\S+)", param, re.M).group(1)
    mstar = float(re.search(r"^Central Mass\s*=\s*(\S+)", param, re.M).group(1))
    id_map = read_id_map(run_dir / "id_map.csv")
    files = list_out_files(run_dir, name)
    if not files:
        raise FileNotFoundError(f"no Out{name}_<step>.dat files in {run_dir}")

    archive = Path(archive) if archive else run_dir / f"{name}.bin"
    if archive.exists():
        archive.unlink()

    sim = rebound.Simulation()
    sim.units = ("yr", "AU", "Msun")
    sim.integrator = "whfast"  # irrelevant: nothing is integrated here
    sim.add(m=mstar, name=_keep("star"))
    order = []  # GENGA ids currently in the sim, in particle order (index+1)

    sg = rebound_sqrt_g()
    first = True
    n_saved = 0
    for path in files:
        snap = read_out_file(path)
        ids = snap["i"].astype(int)
        row_of = {i: k for k, i in enumerate(ids)}
        if first:
            for i in ids:
                sim.add(m=0.0, x=1, name=_keep(id_map[i]))  # placeholder, set below
                order.append(int(i))
            first = False
        else:
            gone = [k for k, i in enumerate(order) if i not in row_of]
            for k in reversed(gone):
                sim.remove(k + 1)
                del order[k]
            if set(order) - set(row_of):
                raise ValueError(f"{path}: contains ids not in the previous snapshot")

        for k, i in enumerate(order):
            p = sim.particles[k + 1]
            r = row_of[i]
            p.m = snap["m"][r]
            p.x, p.y, p.z = snap["x"][r], snap["y"][r], snap["z"][r]
            p.vx, p.vy, p.vz = rows_to_rebound_vel(
                (snap["vx"][r], snap["vy"][r], snap["vz"][r]))
        if len(ids):
            # GENGA Julian years -> days -> code time (day') -> REBOUND yr
            sim.t = (float(snap["t"][0]) * GENGA_YEAR_DAYS * K_GAUSS / sg
                     * time_scale)

        if drop_unbound:
            star = sim.particles[0]
            bad = [k for k in range(1, sim.N)
                   if not (0.0 <= sim.particles[k].orbit(primary=star).e <= 1.0)]
            for k in reversed(bad):
                sim.remove(k)
                del order[k - 1]

        sim.save_to_file(str(archive))
        n_saved += 1

    print(f"Wrote {n_saved} snapshots to {archive}")
    return n_saved


# --------------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("config")
    p.add_argument("--out")
    c = sub.add_parser("convert")
    c.add_argument("run_dir")
    c.add_argument("--archive")
    c.add_argument("--keep-unbound", action="store_true",
                   help="do not drop e>1 bodies (the REBOUND pipeline does)")
    c.add_argument("--time-scale", type=float, default=1.0,
                   help="extra factor applied to the converted time (normally 1)")
    args = ap.parse_args(argv)
    if args.cmd == "prepare":
        prepare(args.config, args.out)
    else:
        convert(args.run_dir, args.archive, not args.keep_unbound, args.time_scale)


if __name__ == "__main__":
    main()

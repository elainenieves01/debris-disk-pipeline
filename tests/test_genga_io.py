"""GENGA bridge: unit conversion round trip and Out-file -> archive conversion.

No GENGA binary is needed: Out files are synthesised from a REBOUND run in
GENGA's documented text format.
"""

import json
import os
import subprocess
import sys

import numpy as np
import pytest
import rebound

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "genga"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "utilities"))

import genga_io as g  # noqa: E402


def _sim():
    sim = rebound.Simulation()
    sim.units = ("yr", "AU", "Msun")
    sim.integrator = "whfast"
    sim.dt = 0.5
    sim.add(m=1.0, name="star")
    sim.add(primary=sim.particles[0], m=1e-3, a=70.0, e=0.0, name="GP")
    sim.add(primary=sim.particles[0], m=1e-8, a=100.0, e=0.01, M=1.0, name="MP_0")
    sim.add(primary=sim.particles[0], m=0.0, a=99.0, e=0.02, M=2.0, name="TP_0")
    sim.add(primary=sim.particles[0], m=0.0, a=101.0, e=0.02, M=3.0, name="TP_1")
    sim.move_to_com()
    return sim


def test_rows_preserve_orbits():
    sim = _sim()
    rows, names = g.sim_to_rows(sim, 1e-10)
    assert names == ["GP", "MP_0", "TP_0", "TP_1"]
    # rebuild from rows and compare elements relative to the star
    new = rebound.Simulation()
    new.units = ("yr", "AU", "Msun")
    new.add(m=1.0)
    for r in rows:
        v = g.rows_to_rebound_vel(r[6:9])
        new.add(m=r[1], x=r[3], y=r[4], z=r[5], vx=v[0], vy=v[1], vz=v[2])
    for k in range(1, 5):
        o1 = sim.particles[k].orbit(primary=sim.particles[0])
        o2 = new.particles[k].orbit(primary=new.particles[0])
        assert o2.a == pytest.approx(o1.a, rel=1e-12)
        assert o2.e == pytest.approx(o1.e, abs=1e-12)


def test_period_in_genga_units():
    # Circular orbit at 1 AU: speed 1 AU/day' and period 2 pi day' in code units
    # (REBOUND's own period is 1.0000189 yr: its G is not exactly 4 pi^2).
    sim = rebound.Simulation()
    sim.units = ("yr", "AU", "Msun")
    sim.add(m=1.0)
    sim.add(m=0.0, a=1.0)
    assert sim.particles[1].P * g.rebound_sqrt_g() == pytest.approx(g.TWO_PI, rel=1e-12)
    v = g.sim_to_rows(sim, 0.0)[0][0][6:9]
    assert np.linalg.norm(v) == pytest.approx(1.0, rel=1e-12)  # 1 AU/day'


def _write_out_files(sim, run_dir, name, n_out, drop_after=None):
    ids = {p.name: i for i, p in enumerate(sim.particles[1:])}
    for step in range(n_out):
        sim.integrate(step * 10.0 + 0.0)
        lines = []
        for p in sim.particles[1:]:
            if drop_after is not None and step >= drop_after and p.name == "TP_0":
                continue
            star = sim.particles[0]
            lines.append(" ".join(repr(v) for v in (
                sim.t * g.rebound_sqrt_g() / (g.GENGA_YEAR_DAYS * g.K_GAUSS), ids[p.name], p.m, 1e-10,
                p.x - star.x, p.y - star.y, p.z - star.z,
                *((np.array([p.vx - star.vx, p.vy - star.vy, p.vz - star.vz])
                   / g.rebound_sqrt_g()).tolist()), 0.0, 0.0, 0.0)))
        (run_dir / f"Out{name}_{step * 1000:012d}.dat").write_text("\n".join(lines) + "\n")
    return ids


def test_convert_roundtrip_and_removal(tmp_path):
    name = "t"
    sim = _sim()
    (tmp_path / "param.dat").write_text(
        f"Output name = {name}\nCentral Mass = 1.0\n")
    (tmp_path / "id_map.csv").write_text(
        "i,name,m_Msun\n0,GP,0.001\n1,MP_0,1e-8\n2,TP_0,0.0\n3,TP_1,0.0\n")
    _write_out_files(sim, tmp_path, name, 4, drop_after=2)

    n = g.convert(tmp_path)
    assert n == 4

    # Read the archive back in a FRESH interpreter, as the pipeline does:
    # REBOUND 5.0.0 name pointers are unreliable when an archive is read in the
    # process that just wrote it (see src/utilities/archive_names.py).
    reader = (
        "import json, sys, rebound\n"
        "sys.path.insert(0, sys.argv[2])\n"
        "from archive_names import check_archive_names\n"
        "snaps = list(rebound.Simulationarchive(sys.argv[1]))\n"
        "print(json.dumps({'checked': check_archive_names(sys.argv[1]),\n"
        "  'N': [s.N for s in snaps], 't': [s.t for s in snaps],\n"
        "  'last': [p.name for p in snaps[-1].particles]}))\n"
    )
    out = subprocess.run(
        [sys.executable, "-I", "-c", reader, str(tmp_path / f"{name}.bin"),
         os.path.join(os.path.dirname(__file__), "..", "src", "utilities")],
        capture_output=True, text=True, check=True).stdout
    got = json.loads(out)
    assert got["checked"] == 4
    assert got["N"] == [5, 5, 4, 4]
    assert got["last"] == ["star", "GP", "MP_0", "TP_1"]
    assert got["t"][3] == pytest.approx(30.0)


def test_list_out_files_orders_by_step(tmp_path):
    for s in (200, 5, 1000):
        (tmp_path / f"Outx_{s:012d}.dat").write_text("")
    (tmp_path / "Outy_000000000001.dat").write_text("")
    assert [p.name for p in g.list_out_files(tmp_path, "x")] == [
        "Outx_000000000005.dat", "Outx_000000000200.dat", "Outx_000000001000.dat"]


def test_param_dat_uses_genga_parser_syntax():
    # GENGA matches whole tokens: "key =" for most keys, but the two column
    # formats are "Input file Format:" / "Output file Format:" (colon, no "=").
    config = {"integration": {"dt_yr": 1, "maxtime": 100000, "time_step": 1000,
                              "exit_max_distance": 1000.0},
              "star": {"mass": 1.0}}
    rows = np.array([[0, 1e-3, 1e-10, 1, 0, 0, 0, 1, 0], [1, 0.0, 1e-10, 2, 0, 0, 0, 1, 0]])
    text = g.build_param_text(config, "x", rows, {})
    lines = text.splitlines()
    assert "Input file Format: << i m r x y z vx vy vz >>" in lines
    assert "Output file Format: << t i m r x y z vx vy vz Sx Sy Sz >>" in lines
    assert not any("Format =" in l for l in lines)
    assert "Integration steps = 100000" in lines
    assert any(l.startswith("Time step in days = 365.2") for l in lines)

import os
import subprocess
import sys

import numpy as np
import pytest

rebound = pytest.importorskip("rebound")
SRC = os.path.join(os.path.dirname(__file__), "..", "src")
for sub in ("simulation", "utilities", "config_io", "plotting", "launch", "mass_models", "diagnostics"):
    sys.path.insert(0, os.path.join(SRC, sub))

import provenance  # noqa: E402
import run_simulation  # noqa: E402


WRITE_ARCHIVE = """
import sys, rebound
sim = rebound.Simulation()
sim.units = ("yr", "AU", "Msun")
sim.add(m=1.0, name="star")
sim.add(m=1e-6, a=100.0, name="MP_0")
sim.integrator = "whfast"
sim.dt = 1.0
for t in sys.argv[2:]:
    sim.integrate(float(t))
    sim.save_to_file(sys.argv[1])
"""


def _archive(path, times):
    # Written by another process, as before a real resume. (REBOUND 5.0.0 can
    # read names back wrong from a small archive written by the same process.)
    subprocess.run([sys.executable, "-c", WRITE_ARCHIVE, str(path), *map(str, times)],
                   check=True)


def test_resumes_from_the_last_snapshot_not_the_older_checkpoint(tmp_path):
    path = tmp_path / "a.bin"
    _archive(path, [0, 1000, 2000])
    snap, why = run_simulation.load_resume_snapshot(path, checkpoint_time=1000.0)
    assert why == "" and snap.t == 2000.0
    assert snap.particles[1].name == "MP_0"


def test_rejects_missing_damaged_or_stale_archives(tmp_path):
    assert run_simulation.load_resume_snapshot(tmp_path / "none.bin", 0.0)[0] is None
    bad = tmp_path / "bad.bin"
    bad.write_bytes(b"not an archive")
    assert run_simulation.load_resume_snapshot(bad, 0.0)[0] is None
    old = tmp_path / "old.bin"
    _archive(old, [0, 1000])
    assert run_simulation.load_resume_snapshot(old, 5000.0)[0] is None


def test_output_times_continue_without_repeating():
    t = run_simulation.remaining_output_times(5000.0, 1000, 3000.0)
    assert list(t) == [4000.0, 5000.0]
    assert len(run_simulation.remaining_output_times(5000.0, 1000, 5000.0)) == 0
    assert np.isclose(run_simulation.remaining_output_times(5000.0, 1000, 2999.9999999)[0], 4000.0)


def test_restarting_a_finished_run_clears_its_outcome_but_keeps_history(tmp_path):
    meta = {"run_uuid": "u", "created": "c1", "command": "x", "git": {}, "software": {}}
    provenance.write_run_metadata(dict(meta), tmp_path)
    provenance.update_run_metadata(tmp_path, outcome="completed", finished="f1")
    provenance.write_run_metadata(dict(meta, run_uuid="other", created="c2"), tmp_path)
    after = provenance.load_run_metadata(tmp_path)
    assert after["run_uuid"] == "u" and "outcome" not in after and "finished" not in after
    assert after["previous_completions"] == [{"outcome": "completed", "finished": "f1"}]

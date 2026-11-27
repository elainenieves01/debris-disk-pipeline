import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "launch"))

import watchdog  # noqa: E402

BASE = dict(outcome=None, running=False, slurm_states=[], node_ok=True, queued_age_s=0,
            config_found=True, has_dump=True, has_bin=True, recent_restarts=0)


def d(**kw):
    return watchdog.decide(**{**BASE, **kw})[0]


def test_finished_run_is_never_restarted():
    assert d(outcome="completed") == "done"
    assert d(outcome="failed", running=False) == "done"


def test_running_run_is_left_alone():
    assert d(running=True) == "running"


def test_dead_run_with_checkpoint_restarts():
    assert d() == "restart"


def test_never_restarts_from_t0_on_top_of_a_bin():
    assert d(has_dump=False, has_bin=True) == "skip"
    assert d(has_dump=False, has_bin=False) == "restart"


def test_crash_loop_guard():
    assert d(recent_restarts=2) == "restart"
    assert d(recent_restarts=3) == "skip"


def test_missing_config_is_reported_not_restarted():
    assert d(config_found=False) == "skip"


def test_queued_slurm_job_waits_while_node_is_fine():
    assert d(slurm_states=["PENDING"]) == "queued"


def test_stuck_queued_job_on_a_drained_node_falls_back():
    assert d(slurm_states=["PENDING"], node_ok=False, queued_age_s=60) == "queued"
    assert d(slurm_states=["PENDING"], node_ok=False, queued_age_s=900) == "restart_cancel_pending"


def test_watch_list_roundtrip_and_restart_counter(tmp_path, monkeypatch):
    monkeypatch.setattr(watchdog, "WATCH_DIR", tmp_path / "watch")
    watchdog.watch("runA", "config/runA.yaml")
    assert watchdog.watched_names() == ["runA"]
    assert watchdog.watched_config("runA") == "config/runA.yaml"
    assert watchdog.recent_restarts("runA") == 0
    watchdog.record_restart("runA")
    watchdog.record_restart("runA")
    assert watchdog.recent_restarts("runA") == 2
    assert watchdog.watched_names() == ["runA"]   # the .restarts file is not a run
    watchdog.unwatch("runA")
    assert watchdog.watched_names() == []


def test_a_live_run_with_an_old_outcome_stays_watched():
    assert d(outcome="completed", running=True) == "running"

"""Tests for exercise 11.5-2.

Edit: ex_celery_2_reports.py
"""

import ex_celery_2_reports as ex
from celery.canvas import chord
from celery.schedules import crontab


def test_workflow_is_a_chord() -> None:
    sig = ex.build_report_workflow([1, 2, 3])
    assert isinstance(sig, chord)
    assert [t.task for t in sig.tasks] == ["reports.process"] * 3
    assert [t.args for t in sig.tasks] == [(1,), (2,), (3,)]
    assert sig.body.task == "reports.combine"


def test_workflow_runs() -> None:
    assert ex.build_report_workflow([1, 2, 3]).delay().get() == 60


def test_pipeline_runs() -> None:
    ex.published.clear()
    ex.build_pipeline([1, 2], 7).delay()
    assert ex.published == [7]


def test_pipeline_publish_ignores_render_output() -> None:
    ex.published.clear()
    ex.build_pipeline([3], 9).delay()
    assert ex.published == [9]


def test_beat_schedule() -> None:
    nightly = ex.beat_schedule["nightly-sales-report"]
    assert nightly["task"] == "reports.process"
    assert nightly["schedule"] == crontab(hour=2, minute=0)
    assert tuple(nightly["args"]) == (1,)
    weekly = ex.beat_schedule["weekly-publish"]
    assert weekly["task"] == "reports.publish"
    assert weekly["schedule"] == crontab(hour=7, minute=30, day_of_week="mon")
    assert tuple(weekly["args"]) == (0,)

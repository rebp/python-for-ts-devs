"""Lesson 11.5 · Background tasks with Celery · exercise 2.

Check your work with: uv run course.py 11.5-2

The Celery app and the four tasks are done. The app runs tasks eagerly, so
the tests run your workflows in this process, without a broker.

- process(store_id) returns {"store": store_id, "sales": ...}.
- combine(results) takes a list of those dicts and returns the total sales.
- render(total) returns a line of text.
- publish(report_id) records that a report went out. It ignores the result
  of the step before it.

1. Write `build_report_workflow(store_ids)`: a chord that runs process for
   every id in parallel (a group of `process.s(i)`) and then passes the list
   of results to combine. Return the signature; don't run it.

2. Write `build_pipeline(store_ids, report_id)`: a chain of the workflow
   from step 1, then render, then publish(report_id). publish must not get
   render's output, so use an immutable signature (`.si`).

3. Fill in `beat_schedule` with two entries:
   - "nightly-sales-report": task "reports.process", every day at 02:00,
     args (1,).
   - "weekly-publish": task "reports.publish", every Monday at 07:30,
     args (0,).
   Use `crontab(...)` for both schedules.
"""

from collections.abc import Iterable
from typing import Any

from celery import Celery
from celery.canvas import Signature

app = Celery("reports")
app.conf.update(
    broker_url="memory://",
    result_backend="cache+memory://",
    task_always_eager=True,
)

published: list[int] = []


@app.task(name="reports.process")
def process(store_id: int) -> dict[str, int]:
    return {"store": store_id, "sales": store_id * 10}


@app.task(name="reports.combine")
def combine(results: list[dict[str, int]]) -> int:
    return sum(r["sales"] for r in results)


@app.task(name="reports.render")
def render(total: int) -> str:
    return f"Total sales: {total}"


@app.task(name="reports.publish")
def publish(report_id: int) -> None:
    published.append(report_id)


def build_report_workflow(store_ids: Iterable[int]) -> Signature:
    raise NotImplementedError("Your code here")


def build_pipeline(store_ids: Iterable[int], report_id: int) -> Signature:
    raise NotImplementedError("Your code here")


beat_schedule: dict[str, dict[str, Any]] = {}

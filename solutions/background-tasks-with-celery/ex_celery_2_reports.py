"""Reference solution for exercise 11.5-2."""

from collections.abc import Iterable
from typing import Any

from celery import Celery, chain, chord, group
from celery.canvas import Signature
from celery.schedules import crontab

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
    return chord(group(process.s(i) for i in store_ids), combine.s())


def build_pipeline(store_ids: Iterable[int], report_id: int) -> Signature:
    return chain(build_report_workflow(store_ids), render.s(), publish.si(report_id))


beat_schedule: dict[str, dict[str, Any]] = {
    "nightly-sales-report": {
        "task": "reports.process",
        "schedule": crontab(hour=2, minute=0),
        "args": (1,),
    },
    "weekly-publish": {
        "task": "reports.publish",
        "schedule": crontab(hour=7, minute=30, day_of_week="mon"),
        "args": (0,),
    },
}

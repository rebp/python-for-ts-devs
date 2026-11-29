"""Lesson 11.5 · Background tasks with Celery · exercise 1.

Check your work with: uv run course.py 11.5-1

The Celery app, the Order model, TransientMailError and deliver() are done.
The app runs tasks eagerly (in this process, no broker), so the tests don't
need Redis. Keep `app_label = "celery_1"`.

1. Write the task `send_receipt(order_id)`. Keep `bind=True` and add
   `max_retries=3` to the decorator.
   - Load the order by id. If its receipt_sent is already True, return
     "skipped" and send nothing (the task may run twice).
   - Call deliver(order). If it raises TransientMailError, retry with
     `raise self.retry(exc=exc, countdown=2 ** self.request.retries)`.
   - After a successful send, set receipt_sent=True and return "sent".

2. Write `place_order(email, total)`. In one transaction, create the Order,
   then enqueue send_receipt with the order's id (not the order) only once
   the transaction commits: `transaction.on_commit(...)` and `.delay(...)`.
   Return the order.
"""

from celery import Celery, Task
from django.db import models

app = Celery("shop")
app.conf.update(
    broker_url="memory://",
    result_backend="cache+memory://",
    task_always_eager=True,
)


class TransientMailError(Exception):
    """The mail server is busy. Trying again later may work."""


class Order(models.Model):
    email = models.EmailField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    receipt_sent = models.BooleanField(default=False)

    class Meta:
        app_label = "celery_1"


outbox: list[str] = []


def deliver(order: Order) -> None:
    """Send the receipt email. The tests replace this with a fake."""
    outbox.append(order.email)


@app.task(bind=True)
def send_receipt(self: Task, order_id: int) -> str:
    raise NotImplementedError("Your code here")


def place_order(email: str, total: str) -> Order:
    raise NotImplementedError("Your code here")

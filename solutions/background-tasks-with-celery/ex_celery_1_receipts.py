"""Reference solution for exercise 11.5-1."""

from celery import Celery, Task
from django.db import models, transaction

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


@app.task(bind=True, max_retries=3)
def send_receipt(self: Task, order_id: int) -> str:
    order = Order.objects.get(pk=order_id)
    if order.receipt_sent:
        return "skipped"
    try:
        deliver(order)
    except TransientMailError as exc:
        raise self.retry(exc=exc, countdown=2**self.request.retries) from exc
    Order.objects.filter(pk=order_id).update(receipt_sent=True)
    return "sent"


@transaction.atomic
def place_order(email: str, total: str) -> Order:
    order = Order.objects.create(email=email, total=total)
    transaction.on_commit(lambda: send_receipt.delay(order.pk))
    return order

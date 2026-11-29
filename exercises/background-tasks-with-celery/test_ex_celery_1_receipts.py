"""Tests for exercise 11.5-1.

Edit: ex_celery_1_receipts.py
"""

import ex_celery_1_receipts as ex
import pytest
from ex_celery_1_receipts import Order, TransientMailError, place_order, send_receipt

from course_django import model_tables

tables = model_tables(Order)
pytestmark = pytest.mark.django_db


class FlakyMailer:
    def __init__(self, failures: int) -> None:
        self.failures = failures
        self.calls = 0

    def __call__(self, order: Order) -> None:
        self.calls += 1
        if self.calls <= self.failures:
            raise TransientMailError("busy")


def make_order(**kwargs: object) -> Order:
    return Order.objects.create(email="ada@example.com", total="9.50", **kwargs)


def test_sends_and_marks_order(monkeypatch: pytest.MonkeyPatch) -> None:
    mailer = FlakyMailer(failures=0)
    monkeypatch.setattr(ex, "deliver", mailer)
    order = make_order()
    assert send_receipt.delay(order.pk).get() == "sent"
    order.refresh_from_db()
    assert order.receipt_sent
    assert mailer.calls == 1


def test_running_twice_sends_once(monkeypatch: pytest.MonkeyPatch) -> None:
    mailer = FlakyMailer(failures=0)
    monkeypatch.setattr(ex, "deliver", mailer)
    order = make_order()
    send_receipt.delay(order.pk)
    assert send_receipt.delay(order.pk).get() == "skipped"
    assert mailer.calls == 1


def test_retries_transient_error(monkeypatch: pytest.MonkeyPatch) -> None:
    mailer = FlakyMailer(failures=1)
    monkeypatch.setattr(ex, "deliver", mailer)
    order = make_order()
    assert send_receipt.delay(order.pk).get() == "sent"
    assert mailer.calls == 2


def test_gives_up_after_max_retries(monkeypatch: pytest.MonkeyPatch) -> None:
    mailer = FlakyMailer(failures=100)
    monkeypatch.setattr(ex, "deliver", mailer)
    order = make_order()
    assert send_receipt.max_retries == 3
    with pytest.raises(TransientMailError):
        send_receipt.delay(order.pk).get()
    assert mailer.calls == 4
    order.refresh_from_db()
    assert not order.receipt_sent


def test_place_order_enqueues_after_commit(
    monkeypatch: pytest.MonkeyPatch, django_capture_on_commit_callbacks
) -> None:
    queued: list[object] = []
    monkeypatch.setattr(send_receipt, "delay", lambda *a, **k: queued.append(a))
    with django_capture_on_commit_callbacks(execute=False) as callbacks:
        order = place_order("ada@example.com", "9.50")
        assert queued == []
    assert Order.objects.filter(pk=order.pk).exists()
    assert len(callbacks) == 1
    callbacks[0]()
    assert queued == [(order.pk,)]


def test_place_order_runs_task(
    monkeypatch: pytest.MonkeyPatch, django_capture_on_commit_callbacks
) -> None:
    monkeypatch.setattr(ex, "deliver", FlakyMailer(failures=0))
    with django_capture_on_commit_callbacks(execute=True):
        order = place_order("ada@example.com", "9.50")
    order.refresh_from_db()
    assert order.receipt_sent

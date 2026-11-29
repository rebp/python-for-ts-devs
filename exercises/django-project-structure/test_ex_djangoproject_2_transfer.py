"""Tests for exercise 14.2-2.

Edit: ex_djangoproject_2_transfer.py
"""

import inspect
from collections.abc import Callable
from typing import Any

import pytest
from ex_djangoproject_2_transfer import (
    Account,
    InsufficientFunds,
    Transfer,
    audit_log,
    transfer,
)

from course_django import model_tables

tables = model_tables(Account, Transfer)
pytestmark = pytest.mark.django_db


@pytest.fixture
def accounts() -> tuple[Account, Account]:
    return Account.objects.create(owner="ada", balance=100), Account.objects.create(
        owner="grace", balance=10
    )


def balances() -> dict[str, int]:
    return dict(Account.objects.values_list("owner", "balance"))


def test_transfer_moves_money_and_notifies_after_commit(
    accounts: tuple[Account, Account],
    django_capture_on_commit_callbacks: Callable[..., Any],
) -> None:
    ada, grace = accounts
    sent: list[str] = []
    with django_capture_on_commit_callbacks() as callbacks:
        record = transfer(ada.pk, grace.pk, 30, sent.append)
        assert sent == []  # not yet: the transaction hasn't committed
    assert len(callbacks) == 1
    callbacks[0]()
    assert sent == ["ada sent 30 to grace"]
    assert balances() == {"ada": 70, "grace": 40}
    assert isinstance(record, Transfer)
    assert (record.source_id, record.target_id, record.amount) == (ada.pk, grace.pk, 30)


def test_insufficient_funds(
    accounts: tuple[Account, Account],
    django_capture_on_commit_callbacks: Callable[..., Any],
) -> None:
    ada, grace = accounts
    with (
        django_capture_on_commit_callbacks() as callbacks,
        pytest.raises(InsufficientFunds),
    ):
        transfer(grace.pk, ada.pk, 50, print)
    assert callbacks == []
    assert balances() == {"ada": 100, "grace": 10}


def test_rolls_back_when_target_is_missing(
    accounts: tuple[Account, Account],
    django_capture_on_commit_callbacks: Callable[..., Any],
) -> None:
    ada, _ = accounts
    sent: list[str] = []
    with (
        django_capture_on_commit_callbacks(execute=True) as callbacks,
        pytest.raises(Account.DoesNotExist),
    ):
        transfer(ada.pk, 9999, 30, sent.append)
    assert callbacks == []
    assert sent == []
    assert balances()["ada"] == 100
    assert not Transfer.objects.exists()


def test_amount_must_be_positive(accounts: tuple[Account, Account]) -> None:
    ada, grace = accounts
    for amount in (0, -5):
        with pytest.raises(ValueError):
            transfer(ada.pk, grace.pk, amount, print)
    assert balances() == {"ada": 100, "grace": 10}


def test_signal_logs_created_transfers_only(accounts: tuple[Account, Account]) -> None:
    ada, grace = accounts
    audit_log.clear()
    record = transfer(ada.pk, grace.pk, 5, lambda message: None)
    record.save()  # a second save is not a creation
    assert audit_log == [f"transfer {record.pk}: 5"]


def test_uses_select_for_update_and_f() -> None:
    source = inspect.getsource(transfer)
    assert "select_for_update" in source
    assert "F(" in source

"""Lesson 11.2 · Django projects: settings, migrations and the admin · exercise 2.

Check your work with: uv run course.py 11.2-2

The models are done. Keep `app_label = "djangoproject_2"`.

1. Write `record_transfer`, a post_save receiver for Transfer (use
   @receiver). When a Transfer row is created (not on later saves), append
   "transfer <pk>: <amount>" to `audit_log`.

2. Write `transfer(source_id, target_id, amount, notify)`. All or nothing:
   - Raise ValueError if amount is not positive.
   - Load the source account with select_for_update(). Raise
     InsufficientFunds if its balance is less than amount.
   - Take amount off the source balance with an F() expression.
   - Then load the target account the same way (Account.DoesNotExist if it
     isn't there) and add amount to its balance with F().
   - Create and return a Transfer.
   - Call notify("<source owner> sent <amount> to <target owner>") only
     after the transaction commits (transaction.on_commit), never if it
     rolls back.
   If anything raises, no balance changes and no Transfer is saved.
"""

from collections.abc import Callable
from typing import Any

from django.db import models

audit_log: list[str] = []


class InsufficientFunds(Exception):
    pass


class Account(models.Model):
    owner = models.CharField(max_length=100)
    balance = models.IntegerField(default=0)

    class Meta:
        app_label = "djangoproject_2"


class Transfer(models.Model):
    source = models.ForeignKey(Account, on_delete=models.PROTECT, related_name="sent")
    target = models.ForeignKey(
        Account, on_delete=models.PROTECT, related_name="received"
    )
    amount = models.IntegerField()

    class Meta:
        app_label = "djangoproject_2"


def record_transfer(
    sender: type[Transfer], instance: Transfer, created: bool, **kwargs: Any
) -> None:
    raise NotImplementedError("Your code here")


def transfer(
    source_id: int, target_id: int, amount: int, notify: Callable[[str], None]
) -> Transfer:
    raise NotImplementedError("Your code here")

"""Reference solution for exercise 14.2-2."""

from collections.abc import Callable
from typing import Any

from django.db import models, transaction
from django.db.models import F
from django.db.models.signals import post_save
from django.dispatch import receiver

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


@receiver(post_save, sender=Transfer)
def record_transfer(
    sender: type[Transfer], instance: Transfer, created: bool, **kwargs: Any
) -> None:
    if created:
        audit_log.append(f"transfer {instance.pk}: {instance.amount}")


@transaction.atomic
def transfer(
    source_id: int, target_id: int, amount: int, notify: Callable[[str], None]
) -> Transfer:
    if amount <= 0:
        raise ValueError("amount must be positive")
    source = Account.objects.select_for_update().get(pk=source_id)
    if source.balance < amount:
        raise InsufficientFunds(f"{source.owner} has {source.balance}")
    Account.objects.filter(pk=source_id).update(balance=F("balance") - amount)
    target = Account.objects.select_for_update().get(pk=target_id)
    Account.objects.filter(pk=target_id).update(balance=F("balance") + amount)
    record = Transfer.objects.create(source=source, target=target, amount=amount)
    message = f"{source.owner} sent {amount} to {target.owner}"
    transaction.on_commit(lambda: notify(message))
    return record

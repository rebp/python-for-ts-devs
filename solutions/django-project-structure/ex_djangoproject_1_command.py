"""Reference solution for exercise 14.2-1."""

from argparse import ArgumentParser
from datetime import timedelta
from typing import Any

from django.core.management.base import BaseCommand, CommandError
from django.db import models
from django.utils import timezone


class Member(models.Model):
    name = models.CharField(max_length=100)
    display_name = models.CharField(max_length=100, blank=True, default="")
    is_active = models.BooleanField(default=True)
    last_seen = models.DateTimeField()

    class Meta:
        app_label = "djangoproject_1"


class Command(BaseCommand):
    help = "Deactivate members who haven't been seen for a number of days."

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("--days", type=int, default=90)
        parser.add_argument("--dry-run", action="store_true")

    def handle(self, *args: Any, **options: Any) -> None:
        days: int = options["days"]
        if days < 1:
            raise CommandError("--days must be at least 1")
        cutoff = timezone.now() - timedelta(days=days)
        stale = Member.objects.filter(is_active=True, last_seen__lt=cutoff)
        if options["dry_run"]:
            self.stdout.write(f"Would deactivate {stale.count()} member(s)")
            return
        count = stale.update(is_active=False)
        self.stdout.write(self.style.SUCCESS(f"Deactivated {count} member(s)"))


def forwards(apps: Any, schema_editor: Any) -> None:
    member_model = apps.get_model("djangoproject_1", "Member")
    for member in member_model.objects.filter(display_name=""):
        member.display_name = member.name.title()
        member.save(update_fields=["display_name"])


def backwards(apps: Any, schema_editor: Any) -> None:
    member_model = apps.get_model("djangoproject_1", "Member")
    member_model.objects.update(display_name="")

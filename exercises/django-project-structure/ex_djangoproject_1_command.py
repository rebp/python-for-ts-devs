"""Lesson 11.2 · Django projects: settings, migrations and the admin · exercise 1.

Check your work with: uv run course.py 11.2-1

The Member model is done. Keep `app_label = "djangoproject_1"`.

1. Write `Command`, a management command (in a project it would live in
   members/management/commands/deactivate_stale.py):
   - help: any short description.
   - add_arguments: `--days` (an int, default 90) and `--dry-run`
     (a flag, False unless given).
   - handle: raise CommandError if days is less than 1. Find active members
     whose last_seen is more than `days` days before now
     (django.utils.timezone.now()).
     - With --dry-run, change nothing and write
       "Would deactivate N member(s)".
     - Otherwise set is_active=False on them in one UPDATE and write
       "Deactivated N member(s)".
   Write with self.stdout.write, not print, so call_command can capture it.

2. Write `forwards(apps, schema_editor)`, the function a data migration
   would pass to migrations.RunPython. Get the model with
   apps.get_model("djangoproject_1", "Member") (don't use the Member class
   above) and set display_name to name.title() for every member whose
   display_name is empty. Leave other members alone.

3. Write `backwards(apps, schema_editor)`, which sets display_name back to
   "" for every member.
"""

from argparse import ArgumentParser
from typing import Any

from django.core.management.base import BaseCommand
from django.db import models


class Member(models.Model):
    name = models.CharField(max_length=100)
    display_name = models.CharField(max_length=100, blank=True, default="")
    is_active = models.BooleanField(default=True)
    last_seen = models.DateTimeField()

    class Meta:
        app_label = "djangoproject_1"


class Command(BaseCommand):
    def add_arguments(self, parser: ArgumentParser) -> None:
        raise NotImplementedError("Your code here")

    def handle(self, *args: Any, **options: Any) -> None:
        raise NotImplementedError("Your code here")


def forwards(apps: Any, schema_editor: Any) -> None:
    raise NotImplementedError("Your code here")


def backwards(apps: Any, schema_editor: Any) -> None:
    raise NotImplementedError("Your code here")

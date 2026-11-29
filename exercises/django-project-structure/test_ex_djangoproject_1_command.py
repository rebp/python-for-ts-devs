"""Tests for exercise 14.2-1.

Edit: ex_djangoproject_1_command.py
"""

from datetime import timedelta
from io import StringIO

import pytest
from django.apps import apps
from django.core.management import call_command
from django.core.management.base import CommandError
from django.utils import timezone
from ex_djangoproject_1_command import Command, Member, backwards, forwards

from course_django import model_tables

tables = model_tables(Member)
pytestmark = pytest.mark.django_db


def make_members() -> None:
    now = timezone.now()
    Member.objects.create(name="ada", last_seen=now - timedelta(days=200))
    Member.objects.create(name="grace", last_seen=now - timedelta(days=100))
    Member.objects.create(name="linus", last_seen=now - timedelta(days=5))
    Member.objects.create(
        name="old", last_seen=now - timedelta(days=300), is_active=False
    )


def run(*args: str) -> str:
    out = StringIO()
    call_command(Command(), *args, stdout=out)
    return out.getvalue()


def active() -> list[str]:
    return sorted(Member.objects.filter(is_active=True).values_list("name", flat=True))


def test_default_days_is_90() -> None:
    make_members()
    assert "Deactivated 2 member(s)" in run()
    assert active() == ["linus"]


def test_days_argument() -> None:
    make_members()
    assert "Deactivated 1 member(s)" in run("--days", "150")
    assert active() == ["grace", "linus"]


def test_dry_run_changes_nothing() -> None:
    make_members()
    assert "Would deactivate 2 member(s)" in run("--dry-run")
    assert active() == ["ada", "grace", "linus"]


def test_bad_days() -> None:
    with pytest.raises(CommandError):
        run("--days", "0")


def test_has_help() -> None:
    assert Command.help


def test_forwards_and_backwards() -> None:
    now = timezone.now()
    Member.objects.create(name="ada lovelace", last_seen=now)
    Member.objects.create(name="grace", display_name="Admiral", last_seen=now)
    forwards(apps, None)
    names = dict(Member.objects.values_list("name", "display_name"))
    assert names == {"ada lovelace": "Ada Lovelace", "grace": "Admiral"}
    backwards(apps, None)
    assert set(Member.objects.values_list("display_name", flat=True)) == {""}

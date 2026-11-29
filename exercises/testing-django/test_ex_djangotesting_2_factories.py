"""Tests for exercise 11.4-2.

Edit: ex_djangotesting_2_factories.py
"""

import datetime as dt
from typing import Any
from unittest.mock import patch

import ex_djangotesting_2_factories as f
import pytest
from ex_djangotesting_2_factories import Author, Book

from course_django import model_tables

tables = model_tables(f)
pytestmark = pytest.mark.django_db

NOW = dt.datetime(2026, 3, 10, 12, 0, tzinfo=dt.UTC)


def test_make_author_defaults_are_unique() -> None:
    first, second = f.make_author(), f.make_author()
    assert first.pk and second.pk
    assert first.name != second.name
    assert first.name.startswith("Author ")
    assert f.make_author(name="Ada").name == "Ada"


def test_make_book_defaults() -> None:
    first, second = f.make_book(), f.make_book()
    assert Book.objects.count() == 2
    assert Author.objects.count() == 2
    assert first.title != second.title
    assert first.title.startswith("Book ")
    assert first.pages == 100
    assert first.published_at is None


def test_make_book_overrides() -> None:
    ada = f.make_author(name="Ada")
    book = f.make_book(title="Notes", author=ada, pages=12, published_at=NOW)
    book.refresh_from_db()
    assert (book.title, book.author, book.pages, book.published_at) == (
        "Notes",
        ada,
        12,
        NOW,
    )
    assert Author.objects.count() == 1


def test_publish_with_injected_now() -> None:
    book = f.publish(f.make_book(), now=NOW)
    book.refresh_from_db()
    assert book.published_at == NOW


def test_publish_reads_the_clock_at_call_time() -> None:
    with patch("django.utils.timezone.now", return_value=NOW):
        book = f.publish(f.make_book())
    book.refresh_from_db()
    assert book.published_at == NOW


@pytest.mark.parametrize(
    ("published_at", "expected"),
    [
        (NOW, True),
        (NOW - dt.timedelta(days=1), True),
        (NOW - dt.timedelta(days=30), True),
        (NOW - dt.timedelta(days=30, seconds=1), False),
        (NOW + dt.timedelta(seconds=1), False),
        (None, False),
    ],
)
def test_is_new_release(published_at: dt.datetime | None, expected: bool) -> None:
    book = f.make_book(published_at=published_at)
    assert f.is_new_release(book, now=NOW) is expected


def test_is_new_release_defaults_to_the_clock() -> None:
    book = f.make_book(published_at=NOW - dt.timedelta(days=2))
    with patch("django.utils.timezone.now", return_value=NOW):
        assert f.is_new_release(book) is True
    with patch("django.utils.timezone.now", return_value=NOW + dt.timedelta(days=60)):
        assert f.is_new_release(book) is False


def test_new_release_titles(django_assert_num_queries: Any) -> None:
    f.make_book(title="Fresh", published_at=NOW - dt.timedelta(days=3))
    f.make_book(title="Edge", published_at=NOW - dt.timedelta(days=30))
    f.make_book(title="Old", published_at=NOW - dt.timedelta(days=31))
    f.make_book(title="Future", published_at=NOW + dt.timedelta(days=1))
    f.make_book(title="Draft")
    with django_assert_num_queries(1):
        titles = f.new_release_titles(now=NOW)
    assert titles == ["Edge", "Fresh"]
    with patch("django.utils.timezone.now", return_value=NOW):
        assert f.new_release_titles() == ["Edge", "Fresh"]

"""Lesson 14.4 · Testing Django with pytest · exercise 2.

Check your work with: uv run course.py 14.4-2

The models are done. Write two small factories for tests, and make the
date logic testable by taking `now` as an argument.

- make_author(**overrides): saves an Author. The default name is unique
  ("Author 1", "Author 2", ...), using the `_ids` counter.
- make_book(**overrides): saves a Book with a unique default title
  ("Book 1", ...), 100 pages, no published_at, and a new author from
  make_author() unless `author` is passed. Any field can be overridden.
- publish(book, now=None): sets published_at to `now`, or to
  timezone.now() at call time when `now` is None, saves and returns the book.
- is_new_release(book, now=None): True when published_at is within the
  last NEW_RELEASE_DAYS days of `now` (the start is inclusive, a date
  in the future doesn't count). Unpublished books are never new.
- new_release_titles(now=None): titles of the new releases, in one query.
"""

import datetime as dt
from itertools import count
from typing import Any

from django.db import models
from django.utils import timezone  # noqa: F401  (you will need it)

NEW_RELEASE_DAYS = 30


class Author(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        app_label = "djangotesting_2"


class Book(models.Model):
    title = models.CharField(max_length=200, unique=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    pages = models.IntegerField()
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        app_label = "djangotesting_2"
        ordering = ("title",)


_ids = count(1)


def make_author(**overrides: Any) -> Author:
    raise NotImplementedError


def make_book(**overrides: Any) -> Book:
    raise NotImplementedError


def publish(book: Book, now: dt.datetime | None = None) -> Book:
    raise NotImplementedError


def is_new_release(book: Book, now: dt.datetime | None = None) -> bool:
    raise NotImplementedError


def new_release_titles(now: dt.datetime | None = None) -> list[str]:
    raise NotImplementedError

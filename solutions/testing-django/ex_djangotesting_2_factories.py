"""Reference solution for exercise 14.4-2."""

import datetime as dt
from itertools import count
from typing import Any

from django.db import models
from django.utils import timezone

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
    fields: dict[str, Any] = {"name": f"Author {next(_ids)}"}
    fields.update(overrides)
    return Author.objects.create(**fields)


def make_book(**overrides: Any) -> Book:
    fields: dict[str, Any] = {"title": f"Book {next(_ids)}", "pages": 100}
    fields.update(overrides)
    if "author" not in fields:
        fields["author"] = make_author()
    return Book.objects.create(**fields)


def publish(book: Book, now: dt.datetime | None = None) -> Book:
    book.published_at = now or timezone.now()
    book.save(update_fields=["published_at"])
    return book


def is_new_release(book: Book, now: dt.datetime | None = None) -> bool:
    if book.published_at is None:
        return False
    now = now or timezone.now()
    return now - dt.timedelta(days=NEW_RELEASE_DAYS) <= book.published_at <= now


def new_release_titles(now: dt.datetime | None = None) -> list[str]:
    now = now or timezone.now()
    since = now - dt.timedelta(days=NEW_RELEASE_DAYS)
    books = Book.objects.filter(published_at__gte=since, published_at__lte=now)
    return list(books.values_list("title", flat=True))

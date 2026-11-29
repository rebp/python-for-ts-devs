"""Tests for exercise 11.1-1.

Edit: ex_djangoorm_1_library.py
"""

import uuid
from datetime import datetime

import pytest
from django.db import IntegrityError, models, transaction
from ex_djangoorm_1_library import Author, Book, Tag

from course_django import model_tables

tables = model_tables(Author, Tag, Book)
pytestmark = pytest.mark.django_db


def make_book(author: Author, title: str, **extra: object) -> Book:
    return Book.objects.create(author=author, title=title, pages=100, **extra)


def test_fields_and_defaults() -> None:
    ada = Author.objects.create(name="Ada")
    book = make_book(ada, "Notes")
    book.refresh_from_db()
    assert isinstance(book.code, uuid.UUID)
    assert book.genre == Book.Genre.FICTION == "fiction"
    assert book.is_published is False
    assert isinstance(book.created_at, datetime)
    assert book.pages == 100
    assert Book._meta.get_field("title").max_length == 200
    assert Book._meta.get_field("code").editable is False
    assert Author._meta.get_field("name").unique
    assert Tag._meta.get_field("name").unique


def test_genre_choices() -> None:
    assert issubclass(Book.Genre, models.TextChoices)
    assert Book.Genre.choices == [
        ("fiction", "Fiction"),
        ("science", "Science"),
        ("history", "History"),
    ]
    book = make_book(Author.objects.create(name="Ada"), "Atoms", genre="science")
    assert book.get_genre_display() == "Science"


def test_relations_work_both_ways() -> None:
    ada = Author.objects.create(name="Ada")
    grace = Author.objects.create(name="Grace")
    notes = make_book(ada, "Notes")
    make_book(ada, "Engines")
    make_book(grace, "Compilers")
    python, history = (
        Tag.objects.create(name="python"),
        Tag.objects.create(name="history"),
    )
    notes.tags.add(python, history)
    assert [b.title for b in ada.books.all()] == ["Engines", "Notes"]
    assert [b.title for b in python.books.all()] == ["Notes"]
    assert list(
        Book.objects.filter(author__name="Grace").values_list("title", flat=True)
    ) == ["Compilers"]
    assert [t.name for t in notes.tags.all()] == ["history", "python"]
    ada.delete()
    assert list(Book.objects.values_list("title", flat=True)) == ["Compilers"]


def test_ordering_and_str() -> None:
    zoe = Author.objects.create(name="Zoe")
    ada = Author.objects.create(name="Ada")
    make_book(zoe, "B side")
    make_book(ada, "A side")
    assert [a.name for a in Author.objects.all()] == ["Ada", "Zoe"]
    assert [str(b) for b in Book.objects.all()] == ["A side by Ada", "B side by Zoe"]
    assert str(ada) == "Ada"
    assert str(Tag.objects.create(name="python")) == "python"


def test_title_unique_per_author() -> None:
    ada = Author.objects.create(name="Ada")
    make_book(ada, "Notes")
    make_book(Author.objects.create(name="Grace"), "Notes")
    with pytest.raises(IntegrityError), transaction.atomic():
        make_book(ada, "Notes")
    names = [c.name for c in Book._meta.constraints]
    assert names == ["unique_title_per_author"]

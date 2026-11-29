"""Tests for exercise 14.1-2.

Edit: ex_djangoorm_2_queries.py
"""

from collections.abc import Callable

import ex_djangoorm_2_queries as q
import pytest
from ex_djangoorm_2_queries import Author, Book, Tag

from course_django import count_queries, model_tables

tables = model_tables(q)
pytestmark = pytest.mark.django_db


@pytest.fixture
def library() -> None:
    ada = Author.objects.create(name="Ada Lovelace")
    grace = Author.objects.create(name="Grace Hopper")
    Author.objects.create(name="Alan Turing")
    python = Tag.objects.create(name="python")
    history = Tag.objects.create(name="history")
    notes = Book.objects.create(
        title="Notes", author=ada, pages=120, year=1843, copies_total=2
    )
    Book.objects.create(title="Engines", author=ada, pages=400, year=1990, copies_out=1)
    compilers = Book.objects.create(
        title="Compilers", author=grace, pages=300, year=2010, copies_total=3
    )
    notes.tags.add(history)
    compilers.tags.add(python, history)


def run_counted[T](func: Callable[[], T]) -> tuple[T, int]:
    with count_queries() as queries:
        result = func()
    return result, len(queries)


def test_available_queryset(library: None) -> None:
    titles = list(Book.objects.available().values_list("title", flat=True))
    assert titles == ["Compilers", "Notes"]
    assert isinstance(Book.objects.filter(pages__gt=0).available(), q.BookQuerySet)


def test_lookups_and_q(library: None) -> None:
    assert run_counted(lambda: q.titles_by_author_name("ada")) == (
        ["Engines", "Notes"],
        1,
    )
    assert q.titles_by_author_name("nobody") == []
    assert run_counted(lambda: q.long_or_recent(350, 2000)) == (
        ["Compilers", "Engines"],
        1,
    )
    assert q.long_or_recent(100, 3000) == ["Compilers", "Engines", "Notes"]


def test_available_and_lend(library: None) -> None:
    assert run_counted(q.available_titles) == (["Compilers", "Notes"], 1)
    notes = Book.objects.get(title="Notes")
    assert run_counted(lambda: q.lend(notes.pk)) == (True, 1)
    assert q.lend(notes.pk) is True
    assert q.lend(notes.pk) is False
    notes.refresh_from_db()
    assert notes.copies_out == 2
    assert q.lend(Book.objects.get(title="Engines").pk) is False
    assert q.available_titles() == ["Compilers"]


def test_annotate_and_aggregate(library: None) -> None:
    assert run_counted(q.book_counts) == (
        {"Ada Lovelace": 2, "Alan Turing": 0, "Grace Hopper": 1},
        1,
    )
    assert run_counted(q.total_pages) == (820, 1)
    Book.objects.all().delete()
    assert q.total_pages() == 0


def test_select_related_avoids_n_plus_one(library: None) -> None:
    assert run_counted(q.titles_with_authors) == (
        ["Compilers (Grace Hopper)", "Engines (Ada Lovelace)", "Notes (Ada Lovelace)"],
        1,
    )


def test_prefetch_related_avoids_n_plus_one(library: None) -> None:
    assert run_counted(q.tags_by_title) == (
        {"Compilers": ["history", "python"], "Engines": [], "Notes": ["history"]},
        2,
    )

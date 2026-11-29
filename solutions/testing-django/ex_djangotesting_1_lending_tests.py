"""Reference solution for exercise 14.4-1."""

import datetime as dt
from collections.abc import Callable
from typing import Any

import pytest
from lending import Author, Book, Loan, overdue_loans

from course_django import model_tables

tables = model_tables(Author, Book, Loan)
pytestmark = pytest.mark.django_db

TODAY = dt.date(2026, 3, 10)


@pytest.fixture
def make_loan() -> Callable[..., Loan]:
    author = Author.objects.create(name="Ada")

    def make(**overrides: Any) -> Loan:
        fields: dict[str, Any] = {"member": "Sam", "due": TODAY, "returned": False}
        fields.update(overrides)
        if "book" not in fields:
            fields["book"] = Book.objects.create(title="Notes", author=author)
        return Loan.objects.create(**fields)

    return make


@pytest.mark.parametrize(
    ("days_late", "expected"),
    [(1, True), (30, True), (0, False), (-1, False)],
)
def test_overdue_depends_on_due_date(
    make_loan: Callable[..., Loan], days_late: int, expected: bool
) -> None:
    make_loan(due=TODAY - dt.timedelta(days=days_late))
    assert (overdue_loans(TODAY) == ["Notes by Ada (Sam)"]) is expected


def test_returned_loans_are_not_overdue(make_loan: Callable[..., Loan]) -> None:
    make_loan(due=TODAY - dt.timedelta(days=5), returned=True)
    assert overdue_loans(TODAY) == []


def test_one_query_however_many_loans(
    make_loan: Callable[..., Loan], django_assert_num_queries: Any
) -> None:
    for days in range(1, 6):
        make_loan(due=TODAY - dt.timedelta(days=days), member=f"m{days}")
    with django_assert_num_queries(1):
        result = overdue_loans(TODAY)
    assert len(result) == 5
    assert result[0] == "Notes by Ada (m5)"

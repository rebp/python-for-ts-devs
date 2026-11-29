"""Lesson 14.4 · Testing Django with pytest · exercise 1.

Check your work with: uv run course.py 14.4-1

Write tests for `overdue_loans` from lending.py in this folder. Use a
fixture that creates the rows, `@pytest.mark.parametrize` for the dates,
and pytest-django's `django_assert_num_queries` to pin the query count.

Your tests should notice an `overdue_loans` that counts a loan due today
as overdue, lists returned loans, or runs one query per loan (N+1).

How it's checked: your tests must pass against lending.py, and fail against
broken versions of it. Run them yourself with:

    uv run pytest exercises/testing-django/ex_djangotesting_1_lending_tests.py
"""

import datetime as dt  # noqa: F401  (delete these comments once you use the imports)

import pytest
from lending import Author, Book, Loan, overdue_loans  # noqa: F401

from course_django import model_tables

tables = model_tables(Author, Book, Loan)
pytestmark = pytest.mark.django_db


def test_placeholder() -> None:
    pytest.fail("Replace this placeholder with your own tests")

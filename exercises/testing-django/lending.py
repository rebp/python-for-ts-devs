"""Loans in a small library app. Exercise 14.4-1 tests this file; don't change it."""

import datetime as dt

from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        app_label = "djangotesting_1"


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")

    class Meta:
        app_label = "djangotesting_1"


class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="loans")
    member = models.CharField(max_length=100)
    due = models.DateField()
    returned = models.BooleanField(default=False)

    class Meta:
        app_label = "djangotesting_1"
        ordering = ("due", "id")


def overdue_loans(today: dt.date) -> list[str]:
    """Loans not returned whose due date is before `today`, as "Title by Author (member)".

    A loan due today isn't overdue yet. Runs one query, however many loans.
    """
    loans = Loan.objects.filter(returned=False, due__lt=today).select_related(
        "book__author"
    )
    return [
        f"{loan.book.title} by {loan.book.author.name} ({loan.member})"
        for loan in loans
    ]

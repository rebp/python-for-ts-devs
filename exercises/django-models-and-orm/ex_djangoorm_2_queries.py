"""Lesson 14.1 · Django models and the ORM · exercise 2.

Check your work with: uv run course.py 14.1-2

The models are done. Write `BookQuerySet.available` and the query functions.
Results follow each model's Meta ordering. The tests also count the SQL
queries each function runs.
"""

from typing import Self

from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        app_label = "djangoorm_2"
        ordering = ("name",)


class Tag(models.Model):
    name = models.CharField(max_length=50)

    class Meta:
        app_label = "djangoorm_2"
        ordering = ("name",)


class BookQuerySet(models.QuerySet["Book"]):
    def available(self) -> Self:
        """Books with at least one copy on the shelf: copies_out < copies_total.

        Compare the two fields in the database with an F expression.
        """
        raise NotImplementedError("Your code here")


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    tags = models.ManyToManyField(Tag, related_name="books", blank=True)
    pages = models.IntegerField()
    year = models.IntegerField()
    copies_total = models.IntegerField(default=1)
    copies_out = models.IntegerField(default=0)

    objects = BookQuerySet.as_manager()

    class Meta:
        app_label = "djangoorm_2"
        ordering = ("title",)


def titles_by_author_name(fragment: str) -> list[str]:
    """Titles of books whose author's name contains `fragment`, ignoring case. One query."""
    raise NotImplementedError("Your code here")


def long_or_recent(min_pages: int, since_year: int) -> list[str]:
    """Titles of books with at least `min_pages` pages OR published in `since_year` or later.

    Use Q objects. One query.
    """
    raise NotImplementedError("Your code here")


def available_titles() -> list[str]:
    """Titles from Book.objects.available(). One query."""
    raise NotImplementedError("Your code here")


def lend(book_id: int) -> bool:
    """Add one to copies_out of an available book in a single UPDATE.

    Use F("copies_out") + 1 so two lends at once can't lose a count.
    Return True if a copy was lent, False if none was left. One query.
    """
    raise NotImplementedError("Your code here")


def book_counts() -> dict[str, int]:
    """Map every author's name to how many books they have, including 0.

    Use annotate with Count. One query.
    """
    raise NotImplementedError("Your code here")


def total_pages() -> int:
    """The sum of pages over all books, 0 when there are none. Use aggregate. One query."""
    raise NotImplementedError("Your code here")


def titles_with_authors() -> list[str]:
    """Every book as "<title> (<author name>)". One query in total, however many books."""
    raise NotImplementedError("Your code here")


def tags_by_title() -> dict[str, list[str]]:
    """Map every book's title to its tag names. Two queries in total, however many books."""
    raise NotImplementedError("Your code here")

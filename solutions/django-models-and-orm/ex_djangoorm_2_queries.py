"""Reference solution for exercise 14.1-2."""

from typing import Self

from django.db import models
from django.db.models import Count, F, Q, Sum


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
        return self.filter(copies_out__lt=F("copies_total"))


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
    return list(
        Book.objects.filter(author__name__icontains=fragment).values_list(
            "title", flat=True
        )
    )


def long_or_recent(min_pages: int, since_year: int) -> list[str]:
    query = Q(pages__gte=min_pages) | Q(year__gte=since_year)
    return list(Book.objects.filter(query).values_list("title", flat=True))


def available_titles() -> list[str]:
    return list(Book.objects.available().values_list("title", flat=True))


def lend(book_id: int) -> bool:
    updated = (
        Book.objects.available()
        .filter(pk=book_id)
        .update(copies_out=F("copies_out") + 1)
    )
    return updated == 1


def book_counts() -> dict[str, int]:
    authors = Author.objects.annotate(book_count=Count("books"))
    return {author.name: author.book_count for author in authors}


def total_pages() -> int:
    return Book.objects.aggregate(total=Sum("pages"))["total"] or 0


def titles_with_authors() -> list[str]:
    books = Book.objects.select_related("author")
    return [f"{book.title} ({book.author.name})" for book in books]


def tags_by_title() -> dict[str, list[str]]:
    books = Book.objects.prefetch_related("tags")
    return {book.title: [tag.name for tag in book.tags.all()] for book in books}

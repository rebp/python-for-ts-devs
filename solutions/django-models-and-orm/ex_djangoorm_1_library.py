"""Reference solution for exercise 11.1-1."""

import uuid

from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        app_label = "djangoorm_1"
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        app_label = "djangoorm_1"
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class Book(models.Model):
    class Genre(models.TextChoices):
        FICTION = "fiction", "Fiction"
        SCIENCE = "science", "Science"
        HISTORY = "history", "History"

    code = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    tags = models.ManyToManyField(Tag, related_name="books", blank=True)
    genre = models.CharField(
        max_length=20, choices=Genre.choices, default=Genre.FICTION
    )
    pages = models.IntegerField()
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "djangoorm_1"
        ordering = ("title",)
        constraints = (
            models.UniqueConstraint(
                fields=["author", "title"], name="unique_title_per_author"
            ),
        )

    def __str__(self) -> str:
        return f"{self.title} by {self.author.name}"

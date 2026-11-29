"""Lesson 11.1 · Django models and the ORM · exercise 1.

Check your work with: uv run course.py 11.1-1

Give these three models their fields, relations and Meta options.
Keep `app_label = "djangoorm_1"` in every Meta.

Author:
- name: text up to 100 characters, unique.
- Ordered by name. str(author) is the name.

Tag:
- name: text up to 50 characters, unique.
- Ordered by name. str(tag) is the name.

Book:
- A nested `Genre(models.TextChoices)` with FICTION = "fiction",
  SCIENCE = "science" and HISTORY = "history" (labels "Fiction",
  "Science", "History").
- code: a UUID, filled in with uuid.uuid4, unique, not editable.
- title: text up to 200 characters.
- author: a ForeignKey to Author that deletes the book with its author,
  with related_name "books" (so `author.books.all()` works).
- tags: a ManyToManyField to Tag, related_name "books", may be empty.
- genre: text up to 20 characters using Genre's choices, default FICTION.
- pages: an integer.
- is_published: a boolean, default False.
- created_at: a date and time set when the row is created.
- Ordered by title. One author can't have two books with the same title
  (a UniqueConstraint named "unique_title_per_author").
- str(book) is "<title> by <author name>".
"""

from django.db import models


class Author(models.Model):
    class Meta:
        app_label = "djangoorm_1"

    def __str__(self) -> str:
        raise NotImplementedError("Your code here")


class Tag(models.Model):
    class Meta:
        app_label = "djangoorm_1"

    def __str__(self) -> str:
        raise NotImplementedError("Your code here")


class Book(models.Model):
    class Meta:
        app_label = "djangoorm_1"

    def __str__(self) -> str:
        raise NotImplementedError("Your code here")

"""Lesson 11.3 · Django REST Framework · exercise 1.

Check your work with: uv run course.py 11.3-1

The Book model is done. Write BookSerializer, a ModelSerializer for it:

- Fields, in this order: id, title, isbn, pages, price, sale_price,
  is_long, created_at. id and created_at are read-only.
- is_long: a read-only computed field, True when the book has 300 pages
  or more.
- title: strip surrounding spaces; a blank title is an error
  "Title can't be blank.".
- isbn: remove dashes; anything other than 13 digits is an error
  "ISBN must have 13 digits.". Save the cleaned value.
- Object-level: if sale_price is given, it must be lower than price,
  otherwise the error is reported on the sale_price field:
  "Sale price must be lower than price.". On a partial update without
  price, compare with the book's current price.
"""

from django.db import models
from rest_framework import serializers


class Book(models.Model):
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20, unique=True)
    pages = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    sale_price = models.DecimalField(
        max_digits=8, decimal_places=2, null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "drf_1"


class BookSerializer(serializers.ModelSerializer):
    pass  # Your code here

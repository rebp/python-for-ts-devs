"""Reference solution for exercise 14.3-1."""

from typing import Any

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
    is_long = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = (
            "id",
            "title",
            "isbn",
            "pages",
            "price",
            "sale_price",
            "is_long",
            "created_at",
        )
        read_only_fields = ("id", "created_at")

    def get_is_long(self, book: Book) -> bool:
        return book.pages >= 300

    def validate_title(self, value: str) -> str:
        title = value.strip()
        if not title:
            raise serializers.ValidationError("Title can't be blank.")
        return title

    def validate_isbn(self, value: str) -> str:
        isbn = value.replace("-", "")
        if len(isbn) != 13 or not isbn.isdigit():
            raise serializers.ValidationError("ISBN must have 13 digits.")
        return isbn

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        price = attrs.get("price", getattr(self.instance, "price", None))
        sale_price = attrs.get("sale_price")
        if sale_price is not None and price is not None and sale_price >= price:
            raise serializers.ValidationError(
                {"sale_price": "Sale price must be lower than price."}
            )
        return attrs

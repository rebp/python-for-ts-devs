"""Tests for exercise 11.3-1.

Edit: ex_drf_1_serializer.py
"""

from decimal import Decimal

import pytest
from ex_drf_1_serializer import Book, BookSerializer
from rest_framework.exceptions import ValidationError

from course_django import model_tables

tables = model_tables(Book)
pytestmark = pytest.mark.django_db

GOOD = {
    "title": "  Notes  ",
    "isbn": "978-0-13-468599-1",
    "pages": 320,
    "price": "30.00",
    "sale_price": "25.00",
}


def test_valid_payload_saves_cleaned_values() -> None:
    serializer = BookSerializer(data=GOOD)
    assert serializer.is_valid(), serializer.errors
    assert serializer.validated_data["title"] == "Notes"
    assert serializer.validated_data["isbn"] == "9780134685991"
    book = serializer.save()
    assert Book.objects.get(pk=book.pk).isbn == "9780134685991"
    data = serializer.data
    assert list(data) == [
        "id",
        "title",
        "isbn",
        "pages",
        "price",
        "sale_price",
        "is_long",
        "created_at",
    ]
    assert data["id"] == book.pk
    assert data["is_long"] is True
    assert data["price"] == "30.00"


def test_read_only_fields_are_ignored() -> None:
    serializer = BookSerializer(data={**GOOD, "id": 999, "is_long": False})
    assert serializer.is_valid(), serializer.errors
    assert "id" not in serializer.validated_data
    assert "is_long" not in serializer.validated_data
    book = serializer.save()
    assert book.pk != 999


def test_field_errors() -> None:
    serializer = BookSerializer(data={**GOOD, "title": "   ", "isbn": "123"})
    assert not serializer.is_valid()
    assert serializer.errors["isbn"] == ["ISBN must have 13 digits."]
    assert "title" in serializer.errors


def test_blank_title_message() -> None:
    serializer = BookSerializer()
    with pytest.raises(ValidationError) as info:
        serializer.validate_title("   ")
    assert info.value.detail == ["Title can't be blank."]


def test_missing_required_fields() -> None:
    serializer = BookSerializer(data={"title": "Notes"})
    assert not serializer.is_valid()
    assert set(serializer.errors) == {"isbn", "pages", "price"}


def test_sale_price_must_be_lower() -> None:
    serializer = BookSerializer(data={**GOOD, "sale_price": "30.00"})
    assert not serializer.is_valid()
    assert serializer.errors["sale_price"] == ["Sale price must be lower than price."]


def test_partial_update_uses_current_price() -> None:
    book = Book.objects.create(
        title="Atoms", isbn="9780000000001", pages=100, price=Decimal("10.00")
    )
    serializer = BookSerializer(book, data={"sale_price": "12.00"}, partial=True)
    assert not serializer.is_valid()
    assert "sale_price" in serializer.errors
    serializer = BookSerializer(book, data={"sale_price": "8.00"}, partial=True)
    assert serializer.is_valid(), serializer.errors
    serializer.save()
    book.refresh_from_db()
    assert book.sale_price == Decimal("8.00")
    assert serializer.data["is_long"] is False

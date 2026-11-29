"""Tests for exercise 3.9-2.

Edit: ex_oop_2_order.py::Order
"""

import pytest
from ex_oop_2_order import Drink, MenuItem, Order

MENU = {"pasta": MenuItem("Pasta", 12.5), "wine": Drink("Wine", 7.0)}


def test_ids_come_from_a_class_counter() -> None:
    first, second = Order(1), Order(2)
    assert second.id == first.id + 1
    assert Order._next_id == second.id + 1
    assert "_next_id" not in vars(second)  # the counter lives on the class
    assert (first.table, first.status, first.items, first.tip) == (1, "open", (), 0)


def test_status_and_items_are_read_only() -> None:
    order = Order(1)
    with pytest.raises(AttributeError):
        order.status = "served"  # type: ignore[misc]
    order.add_item(MENU["pasta"])
    items = order.items
    assert isinstance(items, tuple)
    assert items == (MENU["pasta"],)


def test_tip_setter_validates() -> None:
    order = Order(1)
    order.tip = 2.5
    assert order.tip == 2.5
    with pytest.raises(ValueError):
        order.tip = -1


def test_total_and_from_menu() -> None:
    order = Order.from_menu(3, MENU, "pasta", "wine")
    assert isinstance(order, Order)
    assert order.table == 3
    order.tip = 3
    assert order.total() == 22.5


def test_format_price_is_static() -> None:
    assert Order.format_price(12.5) == "€12.50"
    assert Order.format_price(7) == "€7.00"


def test_advance_follows_the_flow() -> None:
    order = Order.from_menu(1, MENU, "pasta")
    with pytest.raises(ValueError):
        order.advance("served")
    order.advance("cooking")
    with pytest.raises(ValueError):
        order.add_item(MENU["wine"])
    order.advance("ready")
    order.advance("served")
    assert order.status == "served"
    with pytest.raises(ValueError):
        order.advance("open")

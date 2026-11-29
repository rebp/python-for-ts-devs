"""Tests for exercise 3.9-3.

Edit: ex_oop_3_dunders.py::Order
"""

import pytest
from ex_oop_3_dunders import Drink, MenuItem, Order

MENU = {
    "pasta": MenuItem("Pasta", 12.5),
    "pizza": MenuItem("Pizza", 11.0),
    "wine": Drink("Wine", 7.0),
}


def test_container_methods() -> None:
    order = Order.from_menu(3, MENU, "pasta", "wine")
    assert len(order) == 2
    assert list(order) == [MENU["pasta"], MENU["wine"]]
    assert MENU["wine"] in order
    assert MENU["pizza"] not in order


def test_adding_orders_makes_a_new_one() -> None:
    a = Order.from_menu(3, MENU, "pasta")
    a.tip = 2
    b = Order.from_menu(5, MENU, "pizza")
    merged = a + b
    assert isinstance(merged, Order)
    assert merged is not a and merged is not b
    assert merged.table == 3
    assert list(merged) == [MENU["pasta"], MENU["pizza"]]
    assert merged.total() == 25.5
    assert (len(a), len(b)) == (1, 1)
    with pytest.raises(TypeError):
        _ = a + 1  # type: ignore[operator]


def test_sorting_uses_totals() -> None:
    big = Order.from_menu(1, MENU, "pasta", "wine")
    small = Order.from_menu(2, MENU, "pizza")
    assert small < big
    assert sorted([big, small]) == [small, big]


def test_str_and_repr() -> None:
    order = Order.from_menu(3, MENU, "pasta", "wine")
    order.tip = 3
    assert str(order) == f"Order #{order.id} table 3 [open] €22.50"
    assert repr(order) == f"Order(id={order.id}, table=3, items=2)"

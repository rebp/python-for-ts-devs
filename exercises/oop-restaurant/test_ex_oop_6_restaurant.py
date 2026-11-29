"""Tests for exercise 4.9-6.

Edit: ex_oop_6_restaurant.py::Restaurant
"""

import pytest
from ex_oop_6_restaurant import Restaurant, main
from restaurant_kitchen import Drink, HeadChef, MenuItem, Waiter

MENU = {
    "pasta": MenuItem("Pasta", 12.5),
    "pizza": MenuItem("Pizza", 11.0),
    "tiramisu": MenuItem("Tiramisu", 6.0),
    "wine": Drink("Wine", 7.0),
}


def make_restaurant() -> tuple[Restaurant, HeadChef, Waiter, Waiter]:
    restaurant = Restaurant("Da Python", MENU)
    head = HeadChef("Siman", 25)
    raj, ana = Waiter("Raj", 15, head), Waiter("Ana", 15, head)
    restaurant.hire(head, raj, ana)
    return restaurant, head, raj, ana


def test_hire_and_take_order() -> None:
    restaurant, head, raj, ana = make_restaurant()
    assert restaurant.name == "Da Python"
    assert restaurant.staff == [head, raj, ana]
    order = restaurant.take_order(3, "pasta", "wine", tip=3)
    assert restaurant.orders == [order]
    assert (order.table, len(order), order.tip) == (3, 2, 3)
    with pytest.raises(ValueError):
        restaurant.take_order(4, "pizza", tip=-1)


def test_shift_revenue_and_payroll() -> None:
    restaurant, _head, raj, ana = make_restaurant()
    restaurant.take_order(3, "pasta", "wine", tip=3)
    restaurant.take_order(5, "pizza", "tiramisu")
    assert restaurant.revenue() == 0  # nothing served yet
    restaurant.run_shift()
    assert all(order.status == "served" for order in restaurant.orders)
    assert (raj.tips, ana.tips) == (3, 0)  # round-robin: Raj got the first order
    assert restaurant.revenue() == 39.5
    assert restaurant.payroll(8) == {
        "Siman (head chef)": 250,
        "Raj (waiter)": 123,
        "Ana (waiter)": 120,
    }


def test_shift_needs_a_waiter() -> None:
    restaurant = Restaurant("Empty", MENU)
    restaurant.hire(HeadChef("Siman", 25))
    restaurant.take_order(1, "pasta")
    with pytest.raises(RuntimeError):
        restaurant.run_shift()


def test_demo_runs(capsys: pytest.CaptureFixture[str]) -> None:
    main()
    assert "Revenue: €39.50" in capsys.readouterr().out

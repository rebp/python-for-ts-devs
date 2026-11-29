"""Tests for exercise 3.9-4.

Edit: ex_oop_4_staff.py::Staff
"""

import pytest
from ex_oop_4_staff import Chef, HeadChef, Staff
from restaurant_kitchen import Drink, MenuItem, Order


def test_staff_is_abstract() -> None:
    with pytest.raises(TypeError):
        Staff("Nobody", 10)  # type: ignore[abstract]
    assert {"role", "work"} <= Staff.__abstractmethods__


def test_chef_fills_the_contract() -> None:
    chef = Chef("Lin", 20)
    assert isinstance(chef, Staff)
    assert chef.role == "chef"
    assert chef.introduce() == "Hi, I'm Lin, the chef."
    assert str(chef) == "Lin (chef)"
    assert chef.daily_pay(8) == 160


def test_chef_cooks_everything_but_drinks(capsys: pytest.CaptureFixture[str]) -> None:
    order = Order(1)
    order.add_item(MenuItem("Pasta", 12.5))
    order.add_item(Drink("Wine", 7.0))
    Chef("Lin", 20).work(order)
    assert order.status == "ready"
    assert capsys.readouterr().out == "  Lin cooks Pasta\n"


def test_head_chef_overrides_with_super() -> None:
    head = HeadChef("Siman", 25)
    assert isinstance(head, Chef)
    assert head.role == "head chef"
    assert head.introduce() == "Hi, I'm Siman, the head chef. I run this kitchen."
    assert head.daily_pay(8) == 250
    assert "work" not in vars(HeadChef)  # it cooks exactly like a Chef

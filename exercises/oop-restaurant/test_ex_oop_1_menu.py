"""Tests for exercise 4.9-1.

Edit: ex_oop_1_menu.py::MenuItem
"""

from dataclasses import FrozenInstanceError, is_dataclass

import pytest
from ex_oop_1_menu import Drink, MenuItem


def test_menu_item_is_a_frozen_dataclass() -> None:
    pasta = MenuItem("Pasta", 12.5)
    assert is_dataclass(MenuItem)
    assert (pasta.name, pasta.price) == ("Pasta", 12.5)
    assert pasta == MenuItem("Pasta", 12.5)
    assert repr(pasta) == "MenuItem(name='Pasta', price=12.5)"
    with pytest.raises(FrozenInstanceError):
        pasta.price = 1.0  # type: ignore[misc]


def test_negative_price_is_rejected() -> None:
    with pytest.raises(ValueError):
        MenuItem("Free lunch", -1)
    with pytest.raises(ValueError):
        Drink("Free wine", -1)


def test_drink_is_a_menu_item() -> None:
    wine = Drink("Wine", 7.0)
    assert issubclass(Drink, MenuItem)
    assert isinstance(wine, MenuItem)
    assert wine.price == 7.0
    assert wine != MenuItem("Wine", 7.0)  # dataclass equality checks the class too

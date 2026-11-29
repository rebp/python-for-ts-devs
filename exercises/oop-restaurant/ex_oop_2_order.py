"""Lesson 4.9 · OOP in practice: the restaurant · exercise 2.

Check your work with: uv run course.py 4.9-2
"""

from dataclasses import dataclass
from typing import ClassVar  # noqa: F401  (you'll use it)


@dataclass(frozen=True)
class MenuItem:
    name: str
    price: float

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError(f"price can't be negative: {self.price}")


class Drink(MenuItem):
    pass


class Order:
    """One table's order. It moves open → cooking → ready → served.

    Class attributes (shared by every order), annotated with ClassVar:
    - _next_id: ClassVar[int] = 1, a counter for order numbers.
    - _flow: ClassVar[dict[str, str]] =
      {"open": "cooking", "cooking": "ready", "ready": "served"}.

    __init__(table): take self.id from the counter, then increment it on the
    class (Order._next_id += 1). Writing self._next_id += 1 would create a
    new instance attribute and every order would get id 1. Then set
    self.table, self._items = [], self._status = "open" and self._tip = 0.0.
    The leading underscore means "private: use the properties below".

    Properties (read through order.status, not order.status()):
    - status: read-only, so order.status = "x" raises AttributeError.
    - items: a tuple copy of _items, so callers can't change the list.
    - tip, with a @tip.setter that raises ValueError for a negative value.

    Other methods:
    - add_item(item): ValueError unless the order is still "open".
    - total(): the item prices plus the tip.
    - advance(new_status): only the next step in _flow, else ValueError.
    - @classmethod from_menu(cls, table, menu, *names): build an order from
      menu keys, Order.from_menu(3, menu, "pasta", "wine").
    - @staticmethod format_price(amount): 12.5 becomes "€12.50".
    """

    # TODO: add the class attributes _next_id and _flow

    def __init__(self, table: int) -> None:
        raise NotImplementedError("Your code here")

    @property
    def status(self) -> str:
        raise NotImplementedError("Your code here")

    @property
    def items(self) -> tuple[MenuItem, ...]:
        raise NotImplementedError("Your code here")

    @property
    def tip(self) -> float:
        raise NotImplementedError("Your code here")

    # TODO: add a @tip.setter that rejects negative values

    @classmethod
    def from_menu(cls, table: int, menu: dict[str, MenuItem], *names: str) -> Order:
        raise NotImplementedError("Your code here")

    @staticmethod
    def format_price(amount: float) -> str:
        raise NotImplementedError("Your code here")

    def add_item(self, item: MenuItem) -> None:
        raise NotImplementedError("Your code here")

    def total(self) -> float:
        raise NotImplementedError("Your code here")

    def advance(self, new_status: str) -> None:
        raise NotImplementedError("Your code here")

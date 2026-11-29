"""Lesson 3.9 · OOP in practice: the restaurant · exercise 3.

Check your work with: uv run course.py 3.9-3
"""

from collections.abc import Iterator
from dataclasses import dataclass
from typing import ClassVar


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
    """Order from exercise 3.9-2 is done. Add the dunder methods at the bottom
    so orders work with Python's built-in operations.

    - len(order), for item in order and item in order: __len__, __iter__ and
      __contains__, delegating to self._items.
    - order_a + order_b: __add__ returns a NEW Order for order_a's table with
      both orders' items and tips added up. It leaves both inputs unchanged.
      Return NotImplemented for anything that isn't an Order.
    - sorted(orders): __lt__ compares totals. sorted() only needs <.
    - str(order): "Order #1 table 3 [served] €22.50". Reuse format_price.
    - repr(order): "Order(id=1, table=3, items=2)".
    """

    _next_id: ClassVar[int] = 1
    _flow: ClassVar[dict[str, str]] = {
        "open": "cooking",
        "cooking": "ready",
        "ready": "served",
    }

    def __init__(self, table: int) -> None:
        self.id = Order._next_id
        Order._next_id += 1
        self.table = table
        self._items: list[MenuItem] = []
        self._status = "open"
        self._tip = 0.0

    @property
    def status(self) -> str:
        return self._status

    @property
    def items(self) -> tuple[MenuItem, ...]:
        return tuple(self._items)

    @property
    def tip(self) -> float:
        return self._tip

    @tip.setter
    def tip(self, value: float) -> None:
        if value < 0:
            raise ValueError(f"tip can't be negative: {value}")
        self._tip = value

    @classmethod
    def from_menu(cls, table: int, menu: dict[str, MenuItem], *names: str) -> Order:
        order = cls(table)
        for name in names:
            order.add_item(menu[name])
        return order

    @staticmethod
    def format_price(amount: float) -> str:
        return f"€{amount:.2f}"

    def add_item(self, item: MenuItem) -> None:
        if self._status != "open":
            raise ValueError(f"order {self.id} is {self._status}; it can't take items")
        self._items.append(item)

    def total(self) -> float:
        return sum(item.price for item in self._items) + self._tip

    def advance(self, new_status: str) -> None:
        if self._flow.get(self._status) != new_status:
            raise ValueError(f"can't go from {self._status} to {new_status}")
        self._status = new_status

    def __len__(self) -> int:
        raise NotImplementedError("Your code here")

    def __iter__(self) -> Iterator[MenuItem]:
        raise NotImplementedError("Your code here")

    def __contains__(self, item: object) -> bool:
        raise NotImplementedError("Your code here")

    def __add__(self, other: Order) -> Order:
        raise NotImplementedError("Your code here")

    def __lt__(self, other: Order) -> bool:
        raise NotImplementedError("Your code here")

    def __str__(self) -> str:
        raise NotImplementedError("Your code here")

    def __repr__(self) -> str:
        raise NotImplementedError("Your code here")

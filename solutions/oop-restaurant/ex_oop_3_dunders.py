"""Reference solution for exercise 4.9-3."""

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
    """One table's order, moving through open → cooking → ready → served."""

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
        return len(self._items)

    def __iter__(self) -> Iterator[MenuItem]:
        return iter(self._items)

    def __contains__(self, item: object) -> bool:
        return item in self._items

    def __add__(self, other: Order) -> Order:
        if not isinstance(other, Order):
            return NotImplemented
        merged = Order(self.table)
        merged._items = self._items + other._items
        merged._tip = self._tip + other._tip
        return merged

    def __lt__(self, other: Order) -> bool:
        if not isinstance(other, Order):
            return NotImplemented
        return self.total() < other.total()

    def __str__(self) -> str:
        price = self.format_price(self.total())
        return f"Order #{self.id} table {self.table} [{self.status}] {price}"

    def __repr__(self) -> str:
        return f"Order(id={self.id}, table={self.table}, items={len(self)})"

"""The finished restaurant pieces from exercises 3.9-1 to 3.9-5.

Exercises 3.9-4 to 3.9-6 import what they build on from here, so each one
works even if an earlier one isn't finished. It holds the answers to the
earlier exercises: solve those before you read it.
"""

from abc import ABC, abstractmethod
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from functools import wraps
from typing import ClassVar

# ── 3.9-1 · Classes and objects, a frozen dataclass, inheritance (is-a) ──


@dataclass(frozen=True)
class MenuItem:
    name: str
    price: float

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError(f"price can't be negative: {self.price}")


class Drink(MenuItem):
    pass


# ── 3.9-2 and 3.9-3 · Encapsulation, class attributes, decorators, dunders ──


class Order:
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


# ── 3.9-5 · A custom decorator ──


def log_action[S: Staff, R](
    func: Callable[[S, Order], R],
) -> Callable[[S, Order], R]:
    @wraps(func)
    def wrapper(self: S, order: Order) -> R:
        print(f"  [log] {type(self).__name__}.{func.__name__}() by {self.name}")
        return func(self, order)

    return wrapper


# ── 3.9-4 · Abstraction, inheritance, overriding and super() ──


class Staff(ABC):
    def __init__(self, name: str, hourly_rate: float) -> None:
        self.name = name
        self.hourly_rate = hourly_rate

    @property
    @abstractmethod
    def role(self) -> str: ...

    @abstractmethod
    def work(self, order: Order) -> None: ...

    def introduce(self) -> str:
        return f"Hi, I'm {self.name}, the {self.role}."

    def daily_pay(self, hours: float) -> float:
        return self.hourly_rate * hours

    def __str__(self) -> str:
        return f"{self.name} ({self.role})"


class Chef(Staff):
    @property
    def role(self) -> str:
        return "chef"

    @log_action
    def work(self, order: Order) -> None:
        order.advance("cooking")
        for item in order:
            if not isinstance(item, Drink):
                print(f"  {self.name} cooks {item.name}")
        order.advance("ready")


class HeadChef(Chef):
    @property
    def role(self) -> str:
        return "head chef"

    def introduce(self) -> str:
        return super().introduce() + " I run this kitchen."

    def daily_pay(self, hours: float) -> float:
        return super().daily_pay(hours) + 50


# ── 3.9-5 · Composition (has-a) ──


class Waiter(Staff):
    def __init__(self, name: str, hourly_rate: float, chef: Chef) -> None:
        super().__init__(name, hourly_rate)
        self.chef = chef
        self.tips = 0.0

    @property
    def role(self) -> str:
        return "waiter"

    @log_action
    def work(self, order: Order) -> None:
        for item in order:
            if isinstance(item, Drink):
                print(f"  {self.name} pours {item.name}")
        self.chef.work(order)
        order.advance("served")
        self.tips += order.tip
        print(f"  {order}")

    def daily_pay(self, hours: float) -> float:
        return super().daily_pay(hours) + self.tips

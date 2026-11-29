"""Reference solution for exercise 3.9-4."""

from abc import ABC, abstractmethod

from restaurant_kitchen import Drink, Order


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

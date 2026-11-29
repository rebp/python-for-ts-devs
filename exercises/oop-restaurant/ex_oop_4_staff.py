"""Lesson 3.9 · OOP in practice: the restaurant · exercise 4.

Check your work with: uv run course.py 3.9-4
"""

from abc import ABC, abstractmethod  # noqa: F401  (you'll use it)

from restaurant_kitchen import Drink, Order  # noqa: F401  (you'll use Drink)


class Staff(ABC):
    """Make Staff abstract: a contract every kind of staff member must fill.

    Add two abstract members, so Staff("Nobody", 10) raises TypeError:
    - work(self, order): a method decorated with @abstractmethod.
    - role: a read-only property. Stack @property on top of @abstractmethod.

    introduce(), daily_pay() and __str__ are already shared by all staff.
    They call self.role, which each subclass provides.
    """

    def __init__(self, name: str, hourly_rate: float) -> None:
        self.name = name
        self.hourly_rate = hourly_rate

    # TODO: abstract property role and abstract method work(self, order)

    def introduce(self) -> str:
        return f"Hi, I'm {self.name}, the {self.role}."

    def daily_pay(self, hours: float) -> float:
        return self.hourly_rate * hours

    def __str__(self) -> str:
        return f"{self.name} ({self.role})"


class Chef(Staff):
    """A Chef is a Staff member. Fill in the abstract members.

    - role: a property returning "chef".
    - work(order): advance the order to "cooking", print
      "  <name> cooks <item name>" for every item that isn't a Drink, then
      advance it to "ready".
    """

    @property
    def role(self) -> str:
        raise NotImplementedError("Your code here")

    def work(self, order: Order) -> None:
        raise NotImplementedError("Your code here")


class HeadChef(Chef):
    """A HeadChef is a Chef: it cooks the same way, but overrides three things.

    - role: "head chef".
    - introduce(): the parent's sentence plus " I run this kitchen.".
    - daily_pay(hours): the parent's pay plus a 50 bonus.

    Use super() to reuse the parent's code instead of copying it.
    """

    # TODO: override role, introduce and daily_pay

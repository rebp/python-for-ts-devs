"""Reference solution for exercise 3.9-1."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    """A dish on the menu: a value that can't change once it's created."""

    name: str
    price: float

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError(f"price can't be negative: {self.price}")


class Drink(MenuItem):
    """A Drink is a MenuItem (is-a). It inherits the fields and the check."""

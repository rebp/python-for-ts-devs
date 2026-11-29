"""Lesson 4.9 · OOP in practice: the restaurant · exercise 1.

Check your work with: uv run course.py 4.9-1
"""


class MenuItem:
    """Make MenuItem a frozen dataclass with two fields: name (str) and price
    (float).

    A class is the recipe; each MenuItem("Pasta", 12.5) is a dish made from it.

    - Frozen means a dish can't change after it's created: setting
      item.price raises FrozenInstanceError.
    - The dataclass gives you __init__, __repr__ and __eq__ for free, so
      MenuItem("Pizza", 11.0) == MenuItem("Pizza", 11.0) is True.
    - Add __post_init__ that raises ValueError for a negative price.
    """

    # TODO: add @dataclass(frozen=True), the two fields and __post_init__


class Drink:
    """Make Drink inherit from MenuItem. It needs no body of its own.

    A drink *is a* menu item (inheritance), so it gets the fields, the price
    check and equality. Later, the waiter pours drinks and the chef cooks
    everything else, telling them apart with isinstance(item, Drink).
    """

    # TODO: inherit from MenuItem

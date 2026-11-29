"""Lesson 3.9 · OOP in practice: the restaurant · exercise 5.

Check your work with: uv run course.py 3.9-5
"""

from collections.abc import Callable
from functools import wraps  # noqa: F401  (you'll use it)

from restaurant_kitchen import Chef, Drink, Order, Staff  # noqa: F401


def log_action[S: Staff, R](
    func: Callable[[S, Order], R],
) -> Callable[[S, Order], R]:
    """A decorator for a staff member's work(order) method.

    Return a wrapper(self, order) that prints
    "  [log] <ClassName>.<method name>() by <self.name>", for example
    "  [log] Waiter.work() by Raj", then calls func and returns its result.

    Put @wraps(func) on the wrapper. Without it, the decorated method would
    be called "wrapper" and lose its docstring (lesson 7.3 explains why).
    """
    raise NotImplementedError("Your code here")


class Waiter(Staff):
    """A Waiter is a Staff member (inheritance) that has a Chef (composition).

    - __init__(name, hourly_rate, chef): call super().__init__ for the shared
      fields, then store self.chef and self.tips = 0.0.
    - role: "waiter".
    - work(order), decorated with @log_action: print "  <name> pours
      <item name>" for every Drink, hand the order to self.chef.work(order),
      advance it to "served", add order.tip to self.tips, then print
      f"  {order}".
    - daily_pay(hours): the parent's pay plus the tips. Use super().

    The waiter doesn't know or care which kind of Chef it was given: any
    object with a work(order) method would do.
    """

    def __init__(self, name: str, hourly_rate: float, chef: Chef) -> None:
        raise NotImplementedError("Your code here")

    @property
    def role(self) -> str:
        raise NotImplementedError("Your code here")

    def work(self, order: Order) -> None:
        raise NotImplementedError("Your code here")

    def daily_pay(self, hours: float) -> float:
        raise NotImplementedError("Your code here")

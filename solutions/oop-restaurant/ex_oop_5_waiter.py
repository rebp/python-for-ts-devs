"""Reference solution for exercise 4.9-5."""

from collections.abc import Callable
from functools import wraps

from restaurant_kitchen import Chef, Drink, Order, Staff


def log_action[S: Staff, R](
    func: Callable[[S, Order], R],
) -> Callable[[S, Order], R]:
    @wraps(func)
    def wrapper(self: S, order: Order) -> R:
        print(f"  [log] {type(self).__name__}.{func.__name__}() by {self.name}")
        return func(self, order)

    return wrapper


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

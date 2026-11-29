"""Tests for exercise 4.9-5.

Edit: ex_oop_5_waiter.py::Waiter
"""

import pytest
from ex_oop_5_waiter import Waiter, log_action
from restaurant_kitchen import Chef, Drink, MenuItem, Order, Staff


class Greeter(Staff):
    role = "greeter"

    def work(self, order: Order) -> None:
        """Say hello."""
        print(f"  welcome, table {order.table}")


def test_log_action_logs_and_keeps_the_name(
    capsys: pytest.CaptureFixture[str],
) -> None:
    logged = log_action(Greeter.work)
    assert logged.__name__ == "work"
    assert logged.__doc__ == "Say hello."
    assert logged(Greeter("Bo", 10), Order(4)) is None
    assert capsys.readouterr().out == (
        "  [log] Greeter.work() by Bo\n  welcome, table 4\n"
    )


def test_waiter_has_a_chef() -> None:
    chef = Chef("Lin", 20)
    waiter = Waiter("Raj", 15, chef)
    assert isinstance(waiter, Staff)
    assert waiter.chef is chef
    assert (waiter.name, waiter.hourly_rate, waiter.tips) == ("Raj", 15, 0)
    assert waiter.role == "waiter"
    assert hasattr(Waiter.work, "__wrapped__")  # decorated with @log_action


def test_waiter_serves_an_order(capsys: pytest.CaptureFixture[str]) -> None:
    waiter = Waiter("Raj", 15, Chef("Lin", 20))
    order = Order(3)
    order.add_item(MenuItem("Pasta", 12.5))
    order.add_item(Drink("Wine", 7.0))
    order.tip = 3
    waiter.work(order)
    assert order.status == "served"
    assert waiter.tips == 3
    assert waiter.daily_pay(8) == 123
    assert capsys.readouterr().out == (
        "  [log] Waiter.work() by Raj\n"
        "  Raj pours Wine\n"
        "  [log] Chef.work() by Lin\n"
        "  Lin cooks Pasta\n"
        f"  Order #{order.id} table 3 [served] €22.50\n"
    )

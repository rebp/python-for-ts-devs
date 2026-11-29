"""Lesson 4.9 · OOP in practice: the restaurant · exercise 6.

Check your work with: uv run course.py 4.9-6
When the tests pass, run the whole restaurant:
    uv run exercises/oop-restaurant/ex_oop_6_restaurant.py
"""

from restaurant_kitchen import Drink, HeadChef, MenuItem, Order, Staff, Waiter


class Restaurant:
    """The restaurant has a menu, staff and orders (composition again).

    - __init__(name, menu): store both, with empty self.staff and
      self.orders lists.
    - hire(*people): add everyone to self.staff.
    - take_order(table, *names, tip=0.0): build the order with
      Order.from_menu, set its tip through the tip property (so a negative
      tip raises ValueError), add it to self.orders and return it.
    - run_shift(): hand every "open" order to the waiters in turn (first
      order to the first waiter, second to the second, and so on, wrapping
      around). Raise RuntimeError if there are no waiters.
    - revenue(): the sum of the totals of the "served" orders.
    - payroll(hours): {str(person): person.daily_pay(hours)} for all staff.
      This is polymorphism: each kind of staff calculates its own pay.
    """

    def __init__(self, name: str, menu: dict[str, MenuItem]) -> None:
        raise NotImplementedError("Your code here")

    def hire(self, *people: Staff) -> None:
        raise NotImplementedError("Your code here")

    def take_order(self, table: int, *names: str, tip: float = 0.0) -> Order:
        raise NotImplementedError("Your code here")

    def run_shift(self) -> None:
        raise NotImplementedError("Your code here")

    def revenue(self) -> float:
        raise NotImplementedError("Your code here")

    def payroll(self, hours: float) -> dict[str, float]:
        raise NotImplementedError("Your code here")


def main() -> None:
    """The demo. Don't change it: it should print a revenue of €39.50."""
    menu = {
        "pasta": MenuItem("Pasta", 12.5),
        "pizza": MenuItem("Pizza", 11.0),
        "tiramisu": MenuItem("Tiramisu", 6.0),
        "wine": Drink("Wine", 7.0),
    }
    restaurant = Restaurant("Da Python", menu)
    head = HeadChef("Siman", 25)
    restaurant.hire(head, Waiter("Raj", 15, head), Waiter("Ana", 15, head))

    print("── Intros (polymorphism + overriding)")
    for person in restaurant.staff:
        print(person.introduce())

    print("\n── Shift")
    restaurant.take_order(3, "pasta", "wine", tip=3)
    restaurant.take_order(5, "pizza", "tiramisu")
    restaurant.run_shift()

    print("\n── Totals")
    print("Revenue:", Order.format_price(restaurant.revenue()))
    for who, pay in restaurant.payroll(8).items():
        print(f"  {who}: {Order.format_price(pay)}")


if __name__ == "__main__":
    main()

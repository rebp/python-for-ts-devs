"""Reference solution for exercise 3.9-6."""

from restaurant_kitchen import Drink, HeadChef, MenuItem, Order, Staff, Waiter


class Restaurant:
    def __init__(self, name: str, menu: dict[str, MenuItem]) -> None:
        self.name = name
        self.menu = menu
        self.staff: list[Staff] = []
        self.orders: list[Order] = []

    def hire(self, *people: Staff) -> None:
        self.staff.extend(people)

    def take_order(self, table: int, *names: str, tip: float = 0.0) -> Order:
        order = Order.from_menu(table, self.menu, *names)
        order.tip = tip
        self.orders.append(order)
        return order

    def run_shift(self) -> None:
        waiters = [person for person in self.staff if isinstance(person, Waiter)]
        if not waiters:
            raise RuntimeError("hire a waiter before running a shift")
        open_orders = [order for order in self.orders if order.status == "open"]
        for position, order in enumerate(open_orders):
            waiters[position % len(waiters)].work(order)

    def revenue(self) -> float:
        return sum(order.total() for order in self.orders if order.status == "served")

    def payroll(self, hours: float) -> dict[str, float]:
        return {str(person): person.daily_pay(hours) for person in self.staff}


def main() -> None:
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

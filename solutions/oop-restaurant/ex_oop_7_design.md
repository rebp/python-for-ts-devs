# Exercise 4.9-7: Design choices (answer)

1. A waiter isn't a kind of chef, it works with one. Holding a `Chef` lets you
   swap in any chef (a `HeadChef`, or a fake one in a test) without touching
   `Waiter`, and a waiter can't accidentally inherit a chef's `work()` or pay.
   Use inheritance only for a real "is-a" relationship where the subclass can
   stand in everywhere the parent is used, like `HeadChef` for `Chef`.

2. As a Protocol:

   ```python
   class Worker(Protocol):
       name: str
       def work(self, order: Order) -> None: ...
   ```

   You gain structural typing: any class with a matching `work` fits, without
   inheriting from anything, which is how TypeScript interfaces behave. You
   lose shared code (`introduce`, `daily_pay`, `__str__`) and the runtime
   guarantee: an ABC refuses to create an object that is missing an abstract
   method, while a Protocol is only checked by a type checker.

3. Python searches the method resolution order (MRO), which you can print with
   `Sommelier.__mro__`: `Sommelier, Waiter, Chef, Staff, ABC, object`. So
   `Waiter.work` runs. `super()` follows the same order: inside `Waiter` it
   looks in `Chef` next, not straight in `Staff`. That's why `super()` is
   safer than naming the parent class: every class in the chain gets its turn.

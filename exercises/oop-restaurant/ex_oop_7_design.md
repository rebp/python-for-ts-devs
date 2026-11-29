# Exercise 3.9-7: Design choices

Answer these three questions about the restaurant, in your own words:

1. `Waiter` *has a* `Chef` instead of *being* one. Why is composition the
   better fit here, and when would inheritance be the right choice?
2. `Staff` is an abstract base class (ABC). Lesson 3.5 showed `Protocol`.
   Rewrite the idea of "something that can `work(order)`" as a Protocol. What
   do you gain and what do you lose compared with the ABC?
3. Suppose a `Sommelier` is both a `Waiter` and a `Chef`:
   `class Sommelier(Waiter, Chef)`. Which `work()` runs, and how can you check
   the order Python searches the classes in?

Hint: think about which relationship can change at runtime, about nominal
versus structural typing, and about `Sommelier.__mro__`.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/oop-restaurant/ex_oop_7_design.md`.

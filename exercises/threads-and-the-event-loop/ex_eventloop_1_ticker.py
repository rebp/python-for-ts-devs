"""Lesson 8.4 · Threads, callbacks and the event loop · exercise 1.

Check your work with: uv run course.py 8.4-1
"""

import threading  # noqa: F401  (you'll need Thread, Event and Lock)
from collections.abc import Callable


class Ticker:
    """Calls every registered listener with a reading, once per interval.

    - subscribe(listener) adds a callback that takes a float.
    - start() starts a daemon thread. Each tick it calls read() and passes
      the value to every listener. It waits with self._stop.wait(interval),
      not time.sleep, so stop() wakes it up at once.
    - stop() sets the event and joins the thread (with a timeout of 1 s).
    """

    def __init__(self, read: Callable[[], float], interval: float) -> None:
        raise NotImplementedError("Your code here")

    def subscribe(self, listener: Callable[[float], None]) -> None:
        raise NotImplementedError("Your code here")

    def start(self) -> None:
        raise NotImplementedError("Your code here")

    def stop(self) -> None:
        raise NotImplementedError("Your code here")

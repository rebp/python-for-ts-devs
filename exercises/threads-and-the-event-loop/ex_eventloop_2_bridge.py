"""Lesson 8.4 · Threads, callbacks and the event loop · exercise 2.

Check your work with: uv run course.py 8.4-2
"""

import asyncio  # noqa: F401  (you'll need get_running_loop and Queue)
import threading
from collections.abc import Callable


def start_sensor(callback: Callable[[float], None], count: int) -> threading.Thread:
    """A pretend sensor library: calls callback(value) count times from ITS thread."""

    def run() -> None:
        for n in range(count):
            callback(float(n))

    thread = threading.Thread(target=run, daemon=True)
    thread.start()
    return thread


async def collect_readings(count: int) -> list[float]:
    """Start the sensor and return its first count readings, in order.

    The callback runs on the sensor's thread, so it must not touch the
    asyncio.Queue directly. Capture the loop with asyncio.get_running_loop()
    and hand each value over with loop.call_soon_threadsafe(queue.put_nowait, value).
    Then await queue.get() count times.
    """
    raise NotImplementedError("Your code here")

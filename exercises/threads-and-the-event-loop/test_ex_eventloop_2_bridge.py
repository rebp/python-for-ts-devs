"""Tests for exercise 8.4-2.

Edit: ex_eventloop_2_bridge.py::collect_readings
"""

import asyncio
import threading

import ex_eventloop_2_bridge
from ex_eventloop_2_bridge import collect_readings


def run(coro):
    return asyncio.run(asyncio.wait_for(coro, timeout=1))


def test_collects_in_order():
    assert run(collect_readings(5)) == [0.0, 1.0, 2.0, 3.0, 4.0]


def test_zero_readings():
    assert run(collect_readings(0)) == []


def test_queue_is_only_touched_on_the_loop_thread(monkeypatch):
    loop_thread: list[threading.Thread] = []
    wrong: list[str] = []
    original_put = asyncio.Queue.put_nowait

    def checked_put(self, item):
        if threading.current_thread() is not loop_thread[0]:
            wrong.append(threading.current_thread().name)
        return original_put(self, item)

    monkeypatch.setattr(asyncio.Queue, "put_nowait", checked_put)

    async def main():
        loop_thread.append(threading.current_thread())
        return await collect_readings(20)

    assert run(main()) == [float(n) for n in range(20)]
    assert not wrong, "use loop.call_soon_threadsafe to reach the queue"


def test_uses_the_sensor_library(monkeypatch):
    calls: list[int] = []
    original = ex_eventloop_2_bridge.start_sensor

    def spy(callback, count):
        calls.append(count)
        return original(callback, count)

    monkeypatch.setattr(ex_eventloop_2_bridge, "start_sensor", spy)
    run(collect_readings(3))
    assert calls == [3]

"""Tests for exercise 8.4-1.

Edit: ex_eventloop_1_ticker.py::Ticker
"""

import threading
import time

from ex_eventloop_1_ticker import Ticker


def test_calls_every_listener():
    readings = iter(range(1000))
    ticker = Ticker(lambda: float(next(readings)), interval=0.01)
    first: list[float] = []
    second: list[float] = []
    got_three = threading.Event()

    def on_first(value: float) -> None:
        first.append(value)
        if len(first) >= 3:
            got_three.set()

    ticker.subscribe(on_first)
    ticker.subscribe(second.append)
    ticker.start()
    try:
        assert got_three.wait(timeout=1), "listeners weren't called three times"
    finally:
        ticker.stop()
    assert first[:3] == [0.0, 1.0, 2.0]
    assert second[:3] == [0.0, 1.0, 2.0]


def test_runs_on_a_daemon_thread():
    seen: list[threading.Thread] = []
    called = threading.Event()

    def listener(value: float) -> None:
        seen.append(threading.current_thread())
        called.set()

    ticker = Ticker(lambda: 1.0, interval=0.01)
    ticker.subscribe(listener)
    ticker.start()
    try:
        assert called.wait(timeout=1)
    finally:
        ticker.stop()
    assert seen[0] is not threading.main_thread()
    assert seen[0].daemon


def test_stop_is_quick_and_final():
    calls: list[float] = []
    called = threading.Event()

    def listener(value: float) -> None:
        calls.append(value)
        called.set()

    ticker = Ticker(lambda: 1.0, interval=10)
    ticker.subscribe(listener)
    ticker.start()
    assert called.wait(timeout=1)
    start = time.perf_counter()
    ticker.stop()
    assert time.perf_counter() - start < 0.5, "use self._stop.wait(interval)"
    count = len(calls)
    time.sleep(0.05)
    assert len(calls) == count

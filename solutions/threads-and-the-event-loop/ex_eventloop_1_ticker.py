"""Reference solution for exercise 8.4-1."""

import threading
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
        self._read = read
        self._interval = interval
        self._listeners: list[Callable[[float], None]] = []
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def subscribe(self, listener: Callable[[float], None]) -> None:
        with self._lock:
            self._listeners.append(listener)

    def start(self) -> None:
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=1)
            self._thread = None

    def _run(self) -> None:
        while not self._stop.is_set():
            value = self._read()
            with self._lock:
                listeners = list(self._listeners)
            for listener in listeners:
                listener(value)
            self._stop.wait(self._interval)

# Exercise 8.4-3: Spot the thread-safety bugs

Read this code and explain the two bugs, then say how to fix each one.

```python
async def main() -> None:
    queue: asyncio.Queue[float] = asyncio.Queue()
    start_sensor(queue.put_nowait)  # calls back from the sensor's own thread

    while True:
        value = await queue.get()
        asyncio.create_task(save(value))
```

Hint: which thread runs `queue.put_nowait`? And who keeps a reference to the
task that `create_task` returns?

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/threads-and-the-event-loop/ex_eventloop_3_unsafe.md`.

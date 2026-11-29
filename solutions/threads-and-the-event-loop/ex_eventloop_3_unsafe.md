# Exercise 8.4-3: Spot the thread-safety bugs (answer)

1. `queue.put_nowait` runs on the sensor's thread. `asyncio.Queue` is not
   thread-safe: it changes its internal state and wakes waiters without
   telling the event loop, so `await queue.get()` can miss the item and sleep
   forever, or the state can get corrupted. Capture the loop in async code and
   hand over through it:

   ```python
   loop = asyncio.get_running_loop()
   start_sensor(lambda v: loop.call_soon_threadsafe(queue.put_nowait, v))
   ```

2. The loop keeps only a weak reference to tasks, so a task nobody stores can
   be garbage collected before it finishes, and its errors are lost. Keep
   tasks in a set and remove them when they finish:

   ```python
   tasks: set[asyncio.Task[None]] = set()
   task = asyncio.create_task(save(value))
   tasks.add(task)
   task.add_done_callback(tasks.discard)
   ```

   A `TaskGroup` also keeps the references for you.

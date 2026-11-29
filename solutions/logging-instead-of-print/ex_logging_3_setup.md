# Exercise 7.5-3: Set up logging at the entry point (answer)

```python
import logging
from logging.handlers import RotatingFileHandler


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(threadName)s %(message)s",
        handlers=[
            logging.StreamHandler(),
            RotatingFileHandler("app.log", maxBytes=1_000_000, backupCount=3),
        ],
    )
    logging.getLogger(__name__).info("app started")


if __name__ == "__main__":
    main()
```

`basicConfig` applies the format to every handler in the list. It only works
once: later calls do nothing unless you pass `force=True`.

A library cannot know where the app wants its logs, which level it wants or
what format. If the library calls `basicConfig`, it takes that choice away from
the app, and since `basicConfig` only runs once, the app’s own setup may then
be ignored. A library should only create `logging.getLogger(__name__)` and log
to it. The app decides what to show and where.

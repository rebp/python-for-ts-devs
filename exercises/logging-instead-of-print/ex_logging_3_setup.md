# Exercise 7.5-3: Set up logging at the entry point

Write the `main()` setup for a small app. Configure logging once with
`logging.basicConfig`: level INFO, a format that shows the time, level,
logger name, thread name and message, and two handlers: one that writes to
the console and a `RotatingFileHandler` that writes `app.log`, keeps files
under 1 MB and keeps 3 old files. Then explain why a library you publish
should never call `basicConfig` itself.

Hint: `basicConfig` accepts a `handlers=[...]` list, and a library only needs
`logging.getLogger(__name__)`.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in
`solutions/logging-instead-of-print/ex_logging_3_setup.md`.

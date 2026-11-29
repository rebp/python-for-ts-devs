# Exercise 14.3-1: Build one small service end to end

Put the course together in a scratch project: a notes service you could
actually deploy.

1. `uv init notes-service` and add FastAPI, SQLAlchemy and pydantic-settings.
2. Store notes in SQLite through SQLAlchemy (lesson 10.3), with the database URL
   coming from a `Settings` class (12.1-1).
3. Put the routes in an `APIRouter` and inject the database session with a
   `Depends` function that uses `yield` (lessons 5.3 and 10.2).
4. Protect writes with an API key (10.2-1), and add `/health` and the access log
   (12.1-2).
5. Write pytest tests with `TestClient` that override the session dependency
   with an in-memory database (`sqlite://`).
6. Get `uv run ruff check`, `uv run ruff format --check` and `uv run mypy .`
   to pass (lesson 6.3).
7. Ship it in Docker (12.1-3).

Expect it to take an afternoon. Look things up in the earlier lessons as you
go: that's the point.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/40-where-to-go-next/ex40_1_capstone.md`.

"""Lesson 4.6 · Regular expressions · exercise 1.

Check your work with: uv run course.py 4.6-1
"""


def parse_line(line: str) -> dict[str, str] | None:
    """Parse a log line like "2026-01-31 ERROR disk full" into a dict.

    Return {"date": ..., "level": ..., "message": ...} using named groups.
    The date is YYYY-MM-DD, the level is one or more capital letters and the
    message is the rest of the line. The whole line must match; otherwise
    return None.
    """
    raise NotImplementedError("Your code here")

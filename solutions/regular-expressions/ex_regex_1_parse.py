"""Reference solution for exercise 4.6-1."""

import re

LINE = re.compile(r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<level>[A-Z]+) (?P<message>.+)")


def parse_line(line: str) -> dict[str, str] | None:
    """Parse a log line like "2026-01-31 ERROR disk full" into a dict."""
    match = LINE.fullmatch(line)
    return match.groupdict() if match else None

"""Tests for exercise 4.6-1.

Edit: ex_regex_1_parse.py::parse_line
"""

from ex_regex_1_parse import parse_line


def test_parses_named_parts() -> None:
    assert parse_line("2026-01-31 ERROR disk full") == {
        "date": "2026-01-31",
        "level": "ERROR",
        "message": "disk full",
    }


def test_whole_line_must_match() -> None:
    assert parse_line("note: 2026-01-31 INFO started") is None
    assert parse_line("2026-1-31 INFO started") is None
    assert parse_line("2026-01-31 info started") is None
    assert parse_line("2026-01-31 INFO") is None

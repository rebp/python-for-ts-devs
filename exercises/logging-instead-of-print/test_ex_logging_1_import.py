"""Tests for exercise 7.5-1.

Edit: ex_logging_1_import.py::import_rows
"""

import logging

import pytest
from ex_logging_1_import import import_rows


def test_logs_at_the_right_levels_with_lazy_args(
    caplog: pytest.LogCaptureFixture,
) -> None:
    with caplog.at_level(logging.DEBUG, logger="ex_logging_1_import"):
        assert import_rows(["a", " ", "b"]) == 2
    assert [(r.levelname, r.getMessage()) for r in caplog.records] == [
        ("DEBUG", "skipping empty row 1"),
        ("INFO", "imported 2 of 3 rows"),
    ]
    assert all(r.name == "ex_logging_1_import" for r in caplog.records)
    assert caplog.records[-1].args == (2, 3)


def test_empty_input_warns(
    caplog: pytest.LogCaptureFixture, capsys: pytest.CaptureFixture[str]
) -> None:
    with caplog.at_level(logging.DEBUG, logger="ex_logging_1_import"):
        assert import_rows([]) == 0
    assert [(r.levelname, r.getMessage()) for r in caplog.records] == [
        ("WARNING", "no rows to import"),
    ]
    assert capsys.readouterr().out == ""

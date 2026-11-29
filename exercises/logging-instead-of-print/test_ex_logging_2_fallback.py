"""Tests for exercise 7.5-2.

Edit: ex_logging_2_fallback.py::load_settings
"""

import json
import logging

import pytest
from ex_logging_2_fallback import load_settings


def test_valid_settings_log_nothing(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.DEBUG):
        assert load_settings('{"debug": true}') == {"debug": True}
    assert caplog.records == []


@pytest.mark.parametrize(
    ("text", "error"), [("{oops", json.JSONDecodeError), ("[1, 2]", TypeError)]
)
def test_failures_are_logged_with_traceback(
    caplog: pytest.LogCaptureFixture, text: str, error: type[Exception]
) -> None:
    with caplog.at_level(logging.DEBUG):
        assert load_settings(text) == {}
    [record] = caplog.records
    assert record.levelname == "ERROR"
    assert record.name == "ex_logging_2_fallback"
    assert record.getMessage() == "could not load settings"
    assert record.exc_info is not None
    assert isinstance(record.exc_info[1], error)
    assert "Traceback" in caplog.text

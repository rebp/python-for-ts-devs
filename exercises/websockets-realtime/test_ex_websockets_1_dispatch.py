"""Tests for exercise 10.6-1.

Edit: ex_websockets_1_dispatch.py::dispatch
"""

import json

from ex_websockets_1_dispatch import dispatch


def reply(message: object) -> dict:
    raw = message if isinstance(message, str) else json.dumps(message)
    return json.loads(dispatch(raw))


def test_known_types() -> None:
    assert reply({"type": "ping", "payload": 7}) == {"type": "pong", "payload": 7}
    assert reply({"type": "echo", "payload": "hi"}) == {"type": "echo", "payload": "hi"}
    assert reply({"type": "add", "payload": [1, 2, 3.5]}) == {
        "type": "sum",
        "payload": 6.5,
    }


def test_bad_messages_get_error_replies() -> None:
    for bad in ["not json", "[1, 2]", {"payload": 1}, {"type": "dance"}]:
        answer = reply(bad)
        assert answer["type"] == "error", bad
        assert isinstance(answer["payload"], str) and answer["payload"], bad

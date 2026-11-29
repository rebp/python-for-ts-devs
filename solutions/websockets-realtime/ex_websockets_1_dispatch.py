"""Reference solution for exercise 10.5-1."""

import json
from collections.abc import Callable
from typing import Any


def _sum(payload: Any) -> float:
    if not isinstance(payload, list) or not all(
        isinstance(n, (int, float)) and not isinstance(n, bool) for n in payload
    ):
        raise ValueError("add needs a list of numbers")
    return sum(payload)


HANDLERS: dict[str, tuple[str, Callable[[Any], Any]]] = {
    "ping": ("pong", lambda payload: payload),
    "echo": ("echo", lambda payload: payload),
    "add": ("sum", _sum),
}


def _error(reason: str) -> str:
    return json.dumps({"type": "error", "payload": reason})


def dispatch(raw: str) -> str:
    try:
        message = json.loads(raw)
    except json.JSONDecodeError:
        return _error("invalid JSON")
    if not isinstance(message, dict) or "type" not in message:
        return _error("expected an object with a type")
    entry = HANDLERS.get(message["type"])
    if entry is None:
        return _error(f"unknown type: {message['type']!r}")
    reply_type, handle = entry
    try:
        result = handle(message.get("payload"))
    except ValueError as error:
        return _error(str(error))
    return json.dumps({"type": reply_type, "payload": result})

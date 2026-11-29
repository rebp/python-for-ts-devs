"""Lesson 10.6 · WebSockets · exercise 1.

Check your work with: uv run course.py 10.6-1
"""


def dispatch(raw: str) -> str:
    """Route one JSON message and return the JSON reply.

    Every message looks like {"type": ..., "payload": ...}.

    - "ping" replies {"type": "pong", "payload": <same payload>}.
    - "echo" replies {"type": "echo", "payload": <same payload>}.
    - "add" takes a list of numbers and replies {"type": "sum", "payload": <total>}.
    - Invalid JSON, a message that isn't an object, a missing "type"
      or an unknown type replies {"type": "error", "payload": <short reason>}.
    """
    raise NotImplementedError("Your code here")

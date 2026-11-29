"""Lesson 10.6 · WebSockets · exercise 2.

Check your work with: uv run course.py 10.6-2
"""

from websockets.asyncio.server import ServerConnection


class ChatRoom:
    """Keep track of connected clients and pass each message to the others."""

    def __init__(self) -> None:
        self.clients: set[ServerConnection] = set()

    async def handler(self, websocket: ServerConnection) -> None:
        """Register the client, send every message it sends to all other
        clients, and always remove it again when it leaves.

        A client that fails while you send to it must not stop the others.
        """
        raise NotImplementedError("Your code here")

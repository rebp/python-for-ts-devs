"""Reference solution for exercise 10.6-2."""

from websockets.asyncio.server import ServerConnection
from websockets.exceptions import ConnectionClosed


class ChatRoom:
    def __init__(self) -> None:
        self.clients: set[ServerConnection] = set()

    async def handler(self, websocket: ServerConnection) -> None:
        self.clients.add(websocket)
        try:
            async for message in websocket:
                for client in list(self.clients):
                    if client is websocket:
                        continue
                    try:
                        await client.send(message)
                    except ConnectionClosed:
                        self.clients.discard(client)
        finally:
            self.clients.discard(websocket)

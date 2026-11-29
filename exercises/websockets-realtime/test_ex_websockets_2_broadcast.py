"""Tests for exercise 10.6-2.

Edit: ex_websockets_2_broadcast.py::ChatRoom
"""

import asyncio

import pytest
from ex_websockets_2_broadcast import ChatRoom
from websockets.asyncio.client import connect
from websockets.asyncio.server import serve

TIMEOUT = 2


async def wait_for_clients(room: ChatRoom, count: int) -> None:
    async def poll() -> None:
        while len(room.clients) != count:
            await asyncio.sleep(0.01)

    try:
        await asyncio.wait_for(poll(), TIMEOUT)
    except TimeoutError:
        pytest.fail(f"expected {count} registered clients, got {len(room.clients)}")


async def scenario() -> None:
    room = ChatRoom()
    async with serve(room.handler, "127.0.0.1", 0) as server:
        port = server.sockets[0].getsockname()[1]
        uri = f"ws://127.0.0.1:{port}"
        async with connect(uri) as alice, connect(uri) as bob, connect(uri) as cara:
            await wait_for_clients(room, 3)

            await alice.send("hello")
            assert await asyncio.wait_for(bob.recv(), TIMEOUT) == "hello"
            assert await asyncio.wait_for(cara.recv(), TIMEOUT) == "hello"
            with pytest.raises(TimeoutError):
                await asyncio.wait_for(alice.recv(), 0.2)

            await bob.close()
            await wait_for_clients(room, 2)

            await cara.send("still here")
            assert await asyncio.wait_for(alice.recv(), TIMEOUT) == "still here"
        await wait_for_clients(room, 0)


def test_broadcast_to_others_and_cleanup() -> None:
    asyncio.run(asyncio.wait_for(scenario(), 10))

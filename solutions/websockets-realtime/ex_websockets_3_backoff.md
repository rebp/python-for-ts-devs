# Exercise 10.6-3: Design reconnect with backoff (answer)

1. Double the delay after each failed attempt and cap it: 1, 2, 4, 8, 16, 30.
2. The cap keeps the client from waiting minutes after the server is back.
   Without it, the delay grows without limit. Jitter (a small random amount
   added to each delay) spreads clients out. If a thousand clients lost the
   connection together, they would otherwise all reconnect at the same moment
   and overload the server again.
3. A WebSocket has no built-in buffer while it is closed, so the client must
   decide. Put outgoing messages in a bounded queue and send them after the
   reconnect, or drop them and show the user they weren’t sent. Bound the
   queue so memory can’t grow forever. After a reconnect, the client often
   must also ask the server for the current state, because it missed updates.
   Reset the backoff to 1 second once a connection succeeds.

`async for websocket in connect(uri)` in the `websockets` library does this
for you: it retries with capped exponential backoff and resets after a
successful connection.

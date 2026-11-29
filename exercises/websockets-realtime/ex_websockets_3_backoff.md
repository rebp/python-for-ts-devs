# Exercise 10.5-3: Design reconnect with backoff

A live dashboard client keeps one WebSocket open to a server. Sometimes the
server restarts or the network drops. Design how the client reconnects:

1. Write the delays (in seconds) for the first six attempts with exponential
   backoff that starts at 1 second and is capped at 30 seconds.
2. Explain why the delay is capped, and why you add random jitter.
3. Decide what happens to messages the user sends while the client is
   disconnected, and when the backoff resets.

Hint: think about a thousand clients that all lost the connection at the same
moment.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/websockets-realtime/ex_websockets_3_backoff.md`.

# UDSServer (Godot 4.8)

Inherits: `SocketServer`
New in 4.6

A Unix Domain Socket (UDS) server.

## Methods

- `listen(path: String) -> int`: Listens on the socket at `path`. The socket file will be created at the specified path.
- `take_connection() -> StreamPeerUDS`: If a connection is available, returns a StreamPeerUDS with the connection.

# TCPServer (Godot 4.8)

Inherits: `SocketServer`

A TCP server.

## Methods

- `get_local_port() -> int const`: Returns the local port this server is listening to.
- `listen(port: int, bind_address: String = "*") -> int`: Listen on the `port` binding to `bind_address`.
- `take_connection() -> StreamPeerTCP`: If a connection is available, returns a StreamPeerTCP with the connection.

## Removed (do NOT use, old AI training data may still suggest these)

- `is_connection_available() -> bool const` (last seen in 4.5)
- `is_listening() -> bool const` (last seen in 4.5)
- `stop() -> void` (last seen in 4.5)

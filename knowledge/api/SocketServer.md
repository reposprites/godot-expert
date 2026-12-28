# SocketServer (Godot 4.8)

Inherits: `RefCounted`
New in 4.6

An abstract class for servers based on sockets.

## Methods

- `is_connection_available() -> bool const`: Returns `true` if a connection is available for taking.
- `is_listening() -> bool const`: Returns `true` if the server is currently listening for connections.
- `stop() -> void`: Stops listening.
- `take_socket_connection() -> StreamPeerSocket`: If a connection is available, returns a StreamPeerSocket with the connection.

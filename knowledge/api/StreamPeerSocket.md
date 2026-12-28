# StreamPeerSocket (Godot 4.8)

Inherits: `StreamPeer`
New in 4.6

Abstract base class for interacting with socket streams.

## Methods

- `disconnect_from_host() -> void`: Disconnects from host.
- `get_status() -> int const`: Returns the status of the connection.
- `poll() -> int`: Polls the socket, updating its state. See `get_status`.

## Constants

- `STATUS_NONE = 0 [Status]`: The initial status of the `StreamPeerSocket`. This is also the status after disconnecting.
- `STATUS_CONNECTING = 1 [Status]`: A status representing a `StreamPeerSocket` that is connecting to a host.
- `STATUS_CONNECTED = 2 [Status]`: A status representing a `StreamPeerSocket` that is connected to a host.
- `STATUS_ERROR = 3 [Status]`: A status representing a `StreamPeerSocket` in error state.

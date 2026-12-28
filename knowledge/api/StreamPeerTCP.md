# StreamPeerTCP (Godot 4.8)

Inherits: `StreamPeerSocket`

A stream peer that handles TCP connections.

## Methods

- `bind(port: int, host: String = "*") -> int`: Opens the TCP socket, and binds it to the specified local address.
- `connect_to_host(host: String, port: int) -> int`: Connects to the specified `host:port` pair. A hostname will be resolved if valid. Returns `OK` on success.
- `get_connected_host() -> String const`: Returns the IP of this peer.
- `get_connected_port() -> int const`: Returns the port of this peer.
- `get_local_port() -> int const`: Returns the local port to which this peer is bound.
- `set_no_delay(enabled: bool) -> void`: If `enabled` is `true`, packets will be sent immediately. If `enabled` is `false` (the default), packet transfers will be delayed and combined using `Nagle's algorithm`.

## Removed (do NOT use, old AI training data may still suggest these)

- `STATUS_CONNECTED = 2 [Status]` (last seen in 4.5)
- `STATUS_CONNECTING = 1 [Status]` (last seen in 4.5)
- `STATUS_ERROR = 3 [Status]` (last seen in 4.5)
- `STATUS_NONE = 0 [Status]` (last seen in 4.5)
- `disconnect_from_host() -> void` (last seen in 4.5)
- `get_status() -> int const` (last seen in 4.5)
- `poll() -> int` (last seen in 4.5)

# StreamPeerUDS (Godot 4.8)

Inherits: `StreamPeerSocket`
New in 4.6

A stream peer that handles UNIX Domain Socket (UDS) connections.

## Methods

- `bind(path: String) -> int`: Opens the UDS socket, and binds it to the specified socket path.
- `connect_to_host(path: String) -> int`: Connects to the specified UNIX Domain Socket path. Returns `OK` on success.
- `get_connected_path() -> String const`: Returns the socket path of this peer.

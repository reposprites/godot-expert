# SceneMultiplayer (Godot 4.8)

Inherits: `MultiplayerAPI`

High-level multiplayer API implementation.

## Properties

- `allow_object_decoding: bool = false`: If `true`, the MultiplayerAPI will allow encoding and decoding of object during RPCs.
- `auth_callback: Callable = Callable()`: The callback to execute when receiving authentication data sent via `send_auth`. If the `Callable` is empty (default), peers will be automatically accepted as soon as they connect.
- `auth_timeout: float = 3.0`: If set to a value greater than `0.0`, the maximum duration in seconds peers can stay in the authenticating state, after which the authentication will automatically fail. See the `peer_authenticating` and `peer_authentication_failed` signals.
- `max_delta_packet_size: int = 65535` *(since 4.1)*: Maximum size of each delta packet. Higher values increase the chance of receiving full updates in a single frame, but also the chance of causing networking congestion (higher latency, disconnections). See `MultiplayerSynchronizer`.
- `max_sync_packet_size: int = 1350` *(since 4.1)*: Maximum size of each synchronization packet. Higher values increase the chance of receiving full updates in a single frame, but also the chance of packet loss. See `MultiplayerSynchronizer`.
- `refuse_new_connections: bool = false`: If `true`, the MultiplayerAPI's `MultiplayerAPI.multiplayer_peer` refuses new incoming connections.
- `root_path: NodePath = NodePath("")`: The root path to use for RPCs and replication. Instead of an absolute path, a relative path will be used to find the node upon which the RPC should be executed.
- `server_relay: bool = true`: Enable or disable the server feature that notifies clients of other peers' connection/disconnection, and relays messages between them. When this option is `false`, clients won't be automatically notified of other peers and won't be able to send them packets through the server.

## Methods

- `clear() -> void`: Clears the current SceneMultiplayer network state (you shouldn't call this unless you know what you are doing).
- `complete_auth(id: int) -> int`: Mark the authentication step as completed for the remote peer identified by `id`. The `MultiplayerAPI.peer_connected` signal will be emitted for this peer once the remote side also completes the authentication. No further authentication messages are expected to be received from this peer.
- `disconnect_peer(id: int) -> void`: Disconnects the peer identified by `id`, removing it from the list of connected peers, and closing the underlying connection with it.
- `get_authenticating_peers() -> PackedInt32Array`: Returns the IDs of the peers currently trying to authenticate with this `MultiplayerAPI`.
- `send_auth(id: int, data: PackedByteArray) -> int`: Sends the specified `data` to the remote peer identified by `id` as part of an authentication message. This can be used to authenticate peers, and control when `MultiplayerAPI.peer_connected` is emitted (and the remote peer accepted as one of the connected peers).
- `send_bytes(bytes: PackedByteArray, id: int = 0, mode: int = 2, channel: int = 0) -> int`: Sends the given raw `bytes` to a specific peer identified by `id` (see `MultiplayerPeer.set_target_peer`). Default ID is `0`, i.e. broadcast to all peers.

## Signals

- `peer_authenticating(id: int)`: Emitted when this MultiplayerAPI's `MultiplayerAPI.multiplayer_peer` connects to a new peer and a valid `auth_callback` is set. In this case, the `MultiplayerAPI.peer_connected` will not be emitted until `complete_auth` is called with given peer `id`. While in this state, the peer will not be included in the list returned by `MultiplayerAPI.get_peers` (but in the one returned by `get_authenticating_peers`), and only authentication data will be sent or received. See `send_auth` for sending authentication data.
- `peer_authentication_failed(id: int)`: Emitted when this MultiplayerAPI's `MultiplayerAPI.multiplayer_peer` disconnects from a peer for which authentication had not yet completed. See `peer_authenticating`.
- `peer_packet(id: int, packet: PackedByteArray)`: Emitted when this MultiplayerAPI's `MultiplayerAPI.multiplayer_peer` receives a `packet` with custom data (see `send_bytes`). ID is the peer ID of the peer that sent the packet.

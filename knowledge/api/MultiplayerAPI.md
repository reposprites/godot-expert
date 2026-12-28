# MultiplayerAPI (Godot 4.8)

Inherits: `RefCounted`

High-level multiplayer API interface.

## Properties

- `multiplayer_peer: MultiplayerPeer`: The peer object to handle the RPC system (effectively enabling networking when set). Depending on the peer itself, the MultiplayerAPI will become a network server (check with `is_server`) and will set root node's network mode to authority, or it will become a regular client peer. All child nodes are set to inherit the network mode by default. Handling of networking-related events (connection, disconnection, new clients) is done by connecting to MultiplayerAPI's signals.

## Methods

- `create_default_interface() -> MultiplayerAPI static`: Returns a new instance of the default MultiplayerAPI.
- `get_default_interface() -> StringName static`: Returns the default MultiplayerAPI implementation class name. This is usually `"SceneMultiplayer"` when `SceneMultiplayer` is available. See `set_default_interface`.
- `get_peers() -> PackedInt32Array`: Returns the peer IDs of all connected peers of this MultiplayerAPI's `multiplayer_peer`.
- `get_remote_sender_id() -> int`: Returns the sender's peer ID for the RPC currently being executed.
- `get_unique_id() -> int`: Returns the unique peer ID of this MultiplayerAPI's `multiplayer_peer`.
- `has_multiplayer_peer() -> bool`: Returns `true` if there is a `multiplayer_peer` set.
- `is_server() -> bool`: Returns `true` if this MultiplayerAPI's `multiplayer_peer` is valid and in server mode (listening for connections).
- `object_configuration_add(object: Object, configuration: Variant) -> int`: Notifies the MultiplayerAPI of a new `configuration` for the given `object`. This method is used internally by `SceneTree` to configure the root path for this MultiplayerAPI (passing `null` and a valid `NodePath` as `configuration`). This method can be further used by MultiplayerAPI implementations to provide additional features, refer to specific implementation (e.g. `SceneMultiplayer`) for details on how they use it.
- `object_configuration_remove(object: Object, configuration: Variant) -> int`: Notifies the MultiplayerAPI to remove a `configuration` for the given `object`. This method is used internally by `SceneTree` to configure the root path for this MultiplayerAPI (passing `null` and an empty `NodePath` as `configuration`). This method can be further used by MultiplayerAPI implementations to provide additional features, refer to specific implementation (e.g. `SceneMultiplayer`) for details on how they use it.
- `poll() -> int`: Method used for polling the MultiplayerAPI. You only need to worry about this if you set `SceneTree.multiplayer_poll` to `false`. By default, `SceneTree` will poll its MultiplayerAPI(s) for you.
- `rpc(peer: int, object: Object, method: StringName, arguments: Array = []) -> int`: Sends an RPC to the target `peer`. The given `method` will be called on the remote `object` with the provided `arguments`. The RPC may also be called locally depending on the implementation and RPC configuration. See `Node.rpc` and `Node.rpc_config`.
- `set_default_interface(interface_name: StringName) -> void static`: Sets the default MultiplayerAPI implementation class. This method can be used by modules and extensions to configure which implementation will be used by `SceneTree` when the engine starts.

## Signals

- `connected_to_server()`: Emitted when this MultiplayerAPI's `multiplayer_peer` successfully connected to a server. Only emitted on clients.
- `connection_failed()`: Emitted when this MultiplayerAPI's `multiplayer_peer` fails to establish a connection to a server. Only emitted on clients.
- `peer_connected(id: int)`: Emitted when this MultiplayerAPI's `multiplayer_peer` connects with a new peer. ID is the peer ID of the new peer. Clients get notified when other clients connect to the same server. Upon connecting to a server, a client also receives this signal for the server (with ID being 1).
- `peer_disconnected(id: int)`: Emitted when this MultiplayerAPI's `multiplayer_peer` disconnects from a peer. Clients get notified when other clients disconnect from the same server.
- `server_disconnected()`: Emitted when this MultiplayerAPI's `multiplayer_peer` disconnects from server. Only emitted on clients.

## Constants

- `RPC_MODE_DISABLED = 0 [RPCMode]`: Used with `Node.rpc_config` to disable a method or property for all RPC calls, making it unavailable. Default for all methods.
- `RPC_MODE_ANY_PEER = 1 [RPCMode]`: Used with `Node.rpc_config` to set a method to be callable remotely by any peer. Analogous to the `@rpc("any_peer")` annotation. Calls are accepted from all remote peers, no matter if they are node's authority or not.
- `RPC_MODE_AUTHORITY = 2 [RPCMode]`: Used with `Node.rpc_config` to set a method to be callable remotely only by the current multiplayer authority (which is the server by default). Analogous to the `@rpc("authority")` annotation. See `Node.set_multiplayer_authority`.

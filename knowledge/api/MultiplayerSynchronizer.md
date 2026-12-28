# MultiplayerSynchronizer (Godot 4.8)

Inherits: `Node`

Synchronizes properties from the multiplayer authority to the remote peers.

## Properties

- `delta_interval: float = 0.0` *(since 4.1)*: Time interval between delta synchronizations. Used when the replication is set to `SceneReplicationConfig.REPLICATION_MODE_ON_CHANGE`. If set to `0.0` (the default), delta synchronizations happen every network process frame.
- `public_visibility: bool = true`: Whether synchronization should be visible to all peers by default. See `set_visibility_for` and `add_visibility_filter` for ways of configuring fine-grained visibility options.
- `replication_config: SceneReplicationConfig`: Resource containing which properties to synchronize.
- `replication_interval: float = 0.0`: Time interval between synchronizations. Used when the replication is set to `SceneReplicationConfig.REPLICATION_MODE_ALWAYS`. If set to `0.0` (the default), synchronizations happen every network process frame.
- `root_path: NodePath = NodePath("..")`: Node path that replicated properties are relative to.
- `visibility_update_mode: int = 0`: Specifies when visibility filters are updated.

## Methods

- `add_visibility_filter(filter: Callable) -> void`: Adds a peer visibility filter for this synchronizer.
- `get_visibility_for(peer: int) -> bool const`: Queries the current visibility for peer `peer`.
- `remove_visibility_filter(filter: Callable) -> void`: Removes a peer visibility filter from this synchronizer.
- `set_visibility_for(peer: int, visible: bool) -> void`: Sets the visibility of `peer` to `visible`. If `peer` is `0`, the value of `public_visibility` will be updated instead.
- `update_visibility(for_peer: int = 0) -> void`: Updates the visibility of `for_peer` according to visibility filters. If `for_peer` is `0` (the default), all peers' visibilties are updated.

## Signals

- `delta_synchronized()` *(since 4.1)*: Emitted when a new delta synchronization state is received by this synchronizer after the properties have been updated.
- `synchronized()`: Emitted when a new synchronization state is received by this synchronizer after the properties have been updated.
- `visibility_changed(for_peer: int)`: Emitted when visibility of `for_peer` is updated. See `update_visibility`.

## Constants

- `VISIBILITY_PROCESS_IDLE = 0 [VisibilityUpdateMode]`: Visibility filters are updated during process frames (see `Node.NOTIFICATION_INTERNAL_PROCESS`).
- `VISIBILITY_PROCESS_PHYSICS = 1 [VisibilityUpdateMode]`: Visibility filters are updated during physics frames (see `Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS`).
- `VISIBILITY_PROCESS_NONE = 2 [VisibilityUpdateMode]`: Visibility filters are not updated automatically, and must be updated manually by calling `update_visibility`.

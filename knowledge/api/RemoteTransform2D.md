# RemoteTransform2D (Godot 4.8)

Inherits: `Node2D`

RemoteTransform2D pushes its own `Transform2D` to another `Node2D` derived node in the scene.

## Properties

- `remote_path: NodePath = NodePath("")`: The `NodePath` to the remote node, relative to the RemoteTransform2D's position in the scene.
- `update_position: bool = true`: If `true`, the remote node's position is updated.
- `update_rotation: bool = true`: If `true`, the remote node's rotation is updated.
- `update_scale: bool = true`: If `true`, the remote node's scale is updated.
- `use_global_coordinates: bool = true`: If `true`, global coordinates are used. If `false`, local coordinates are used.

## Methods

- `force_update_cache() -> void`: `RemoteTransform2D` caches the remote node. It may not notice if the remote node disappears; `force_update_cache` forces it to update the cache again.

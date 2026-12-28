# PackedScene (Godot 4.8)

Inherits: `Resource`

An abstraction of a serialized scene.

## Methods

- `can_instantiate() -> bool const`: Returns `true` if the scene file has nodes.
- `get_state() -> SceneState const`: Returns the `SceneState` representing the scene file contents.
- `instantiate(edit_state: int = 0) -> Node const`: Instantiates the scene's node hierarchy. Triggers child scene instantiation(s). Triggers a `Node.NOTIFICATION_SCENE_INSTANTIATED` notification on the root node.
- `pack(path: Node) -> int`: Packs the `path` node, and all owned sub-nodes, into this `PackedScene`. Any existing data will be cleared. See `Node.owner`.

## Constants

- `GEN_EDIT_STATE_DISABLED = 0 [GenEditState]`: If passed to `instantiate`, blocks edits to the scene state.
- `GEN_EDIT_STATE_INSTANCE = 1 [GenEditState]`: If passed to `instantiate`, provides local scene resources to the local scene.
- `GEN_EDIT_STATE_MAIN = 2 [GenEditState]`: If passed to `instantiate`, provides local scene resources to the local scene. Only the main scene should receive the main edit state.
- `GEN_EDIT_STATE_MAIN_INHERITED = 3 [GenEditState]`: It's similar to `GEN_EDIT_STATE_MAIN`, but for the case where the scene is being instantiated to be the base of another one.

## Removed (do NOT use, old AI training data may still suggest these)

- `_bundled: Dictionary = { "conn_count": 0, "conns": PackedInt32Array(), "editable_instances": [], "names": PackedStringArray(), "node_count": 0, "node_paths": [], "nodes": PackedInt32Array(), "variants": [], "version": 3 }` (last seen in 4.3)

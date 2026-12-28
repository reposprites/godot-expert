# MultiplayerSpawner (Godot 4.8)

Inherits: `Node`

Automatically replicates spawnable nodes from the authority to other multiplayer peers.

## Properties

- `spawn_function: Callable`: Method called on all peers when a custom `spawn` is requested by the authority. Will receive the `data` parameter, and should return a `Node` that is not in the scene tree.
- `spawn_limit: int = 0`: Maximum number of nodes allowed to be spawned by this spawner. Includes both spawnable scenes and custom spawns.
- `spawn_path: NodePath = NodePath("")`: Path to the spawn root. Spawnable scenes that are added as direct children are replicated to other peers.

## Methods

- `add_spawnable_scene(path: String) -> void`: Adds a scene path to spawnable scenes, making it automatically replicated from the multiplayer authority to other peers when added as children of the node pointed by `spawn_path`.
- `clear_spawnable_scenes() -> void`: Clears all spawnable scenes. Does not despawn existing instances on remote peers.
- `get_spawnable_scene(index: int) -> String const`: Returns the spawnable scene path by index.
- `get_spawnable_scene_count() -> int const`: Returns the count of spawnable scene paths.
- `spawn(data: Variant = null) -> Node`: Requests a custom spawn, with `data` passed to `spawn_function` on all peers. Returns the locally spawned node instance already inside the scene tree, and added as a child of the node pointed by `spawn_path`.

## Signals

- `despawned(node: Node)`: Emitted when a spawnable scene or custom spawn was despawned by the multiplayer authority. Only called on remote peers.
- `spawned(node: Node)`: Emitted when a spawnable scene or custom spawn was spawned by the multiplayer authority. Only called on remote peers.

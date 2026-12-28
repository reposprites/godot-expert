# ScenePaint2DEditor (Godot 4.8)

Inherits: `Control`
New in 4.8

Class for interacting with the 2D editor's Scene Paint Mode.

## Methods

- `get_painted_scene() -> Node2D const`: Returns the painted scene, or `null` if none is selected. The returned scene's properties can be edited.
- `register_scene_provider(control: Control, callback: Callable) -> void`: Registers a custom scene provider.
- `set_painted_scene(scene: Node2D) -> void`: Sets the scene sample to be painted.
- `unregister_scene_provider(control: Control) -> void`: Removes a previously registered scene provider.

## Signals

- `scene_painted(node: Node2D)`: Emitted for each new node created during drawing.

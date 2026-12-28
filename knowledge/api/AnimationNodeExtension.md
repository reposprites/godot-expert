# AnimationNodeExtension (Godot 4.8)

Inherits: `AnimationNode`
New in 4.4

Base class for extending `AnimationRootNode`s from GDScript, C#, or C++.

## Methods

- `_process_animation_node(playback_info: PackedFloat64Array, test_only: bool) -> PackedFloat32Array virtual required`: A version of the `AnimationNode._process` method that is meant to be overridden by custom nodes. It returns a `PackedFloat32Array` with the processed animation data.
- `get_remaining_time(node_info: PackedFloat32Array, break_loop: bool) -> float static`: Returns the animation's remaining time for the given node info. For looping animations, it will only return the remaining time if `break_loop` is `true`, a large integer value will be returned otherwise.
- `is_looping(node_info: PackedFloat32Array) -> bool static`: Returns `true` if the animation for the given `node_info` is looping.

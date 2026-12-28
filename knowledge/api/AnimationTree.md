# AnimationTree (Godot 4.8)

Inherits: `AnimationMixer`

A node used for advanced animation transitions in an `AnimationPlayer`.

## Properties

- `advance_expression_base_node: NodePath = NodePath(".")`: The path to the `Node` used to evaluate the `AnimationNode` `Expression` if one is not explicitly specified internally.
- `anim_player: NodePath = NodePath("")`: The path to the `AnimationPlayer` used for animating.
- `callback_mode_discrete: int = 2` *(since 4.3)*
- `deterministic: bool = true` *(since 4.2)*
- `tree_root: AnimationRootNode`: The root animation node of this `AnimationTree`. See `AnimationRootNode`.

## Methods

- `get_process_callback() -> int const` *(since 4.2)* **deprecated** Use `AnimationMixer.callback_mode_process` instead.: Returns the process notification in which to update animations.
- `set_process_callback(mode: int) -> void` *(since 4.2)* **deprecated** Use `AnimationMixer.callback_mode_process` instead.: Sets the process notification in which to update animations.

## Signals

- `animation_player_changed()`: Emitted when the `anim_player` is changed.

## Constants

- `ANIMATION_PROCESS_PHYSICS = 0 [AnimationProcessCallback]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_PHYSICS`.
- `ANIMATION_PROCESS_IDLE = 1 [AnimationProcessCallback]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_IDLE`.
- `ANIMATION_PROCESS_MANUAL = 2 [AnimationProcessCallback]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL`.

## Removed (do NOT use, old AI training data may still suggest these)

- `_post_process_key_value(animation: Animation, track: int, value: Variant, object: Object, object_idx: int) -> Variant virtual const` (last seen in 4.1)
- `active: bool = false` (last seen in 4.1)
- `advance(delta: float) -> void` (last seen in 4.1)
- `animation_finished(anim_name: StringName)` (last seen in 4.1)
- `animation_started(anim_name: StringName)` (last seen in 4.1)
- `audio_max_polyphony: int = 32` (last seen in 4.1)
- `get_root_motion_position() -> Vector3 const` (last seen in 4.1)
- `get_root_motion_position_accumulator() -> Vector3 const` (last seen in 4.1)
- `get_root_motion_rotation() -> Quaternion const` (last seen in 4.1)
- `get_root_motion_rotation_accumulator() -> Quaternion const` (last seen in 4.1)
- `get_root_motion_scale() -> Vector3 const` (last seen in 4.1)
- `get_root_motion_scale_accumulator() -> Vector3 const` (last seen in 4.1)
- `process_callback: int = 1` (last seen in 4.1)
- `root_motion_track: NodePath = NodePath("")` (last seen in 4.1)

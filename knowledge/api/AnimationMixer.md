# AnimationMixer (Godot 4.8)

Inherits: `Node`
New in 4.2

Base class for `AnimationPlayer` and `AnimationTree`.

## Properties

- `active: bool = true`: If `true`, the `AnimationMixer` will be processing.
- `audio_max_polyphony: int = 32`: The number of possible simultaneous sounds for each of the assigned AudioStreamPlayers.
- `callback_mode_discrete: int = 1` *(since 4.3)*: Ordinarily, tracks can be set to `Animation.UPDATE_DISCRETE` to update infrequently, usually when using nearest interpolation.
- `callback_mode_method: int = 0`: The call mode used for "Call Method" tracks.
- `callback_mode_process: int = 1`: The process notification in which to update animations.
- `deterministic: bool = false`: If `true`, the blending uses the deterministic algorithm. The total weight is not normalized and the result is accumulated with an initial value (`0` or a `"RESET"` animation if present).
- `reset_on_save: bool = true`: This is used by the editor. If set to `true`, the scene will be saved with the effects of the reset animation (the animation with the key `"RESET"`) applied as if it had been seeked to time 0, with the editor keeping the values that the scene had before saving.
- `root_motion_local: bool = false` *(since 4.4)*: If `true`, `get_root_motion_position` value is extracted as a local translation value before blending. In other words, it is treated like the translation is done after the rotation.
- `root_motion_track: NodePath = NodePath("")`: The path to the Animation track used for root motion. Paths must be valid scene-tree paths to a node, and must be specified starting from the parent node of the node that will reproduce the animation. The `root_motion_track` uses the same format as `Animation.track_set_path`, but note that a bone must be specified.
- `root_node: NodePath = NodePath("..")`: The node which node path references will travel from.

## Methods

- `_post_process_key_value(animation: Animation, track: int, value: Variant, object_id: int, object_sub_idx: int) -> Variant virtual const`: A virtual function for processing after getting a key during playback.
- `add_animation_library(name: StringName, library: AnimationLibrary) -> int`: Adds `library` to the animation player, under the key `name`.
- `advance(delta: float) -> void`: Manually advance the animations by the specified time (in seconds).
- `capture(name: StringName, duration: float, trans_type: int = 0, ease_type: int = 0) -> void` *(since 4.3)*: If the animation track specified by `name` has an option `Animation.UPDATE_CAPTURE`, stores current values of the objects indicated by the track path as a cache. If there is already a captured cache, the old cache is discarded.
- `clear_caches() -> void`: `AnimationMixer` caches animated nodes. It may not notice if a node disappears; `clear_caches` forces it to update the cache again.
- `find_animation(animation: Animation) -> StringName const`: Returns the key of `animation` or an empty `StringName` if not found.
- `find_animation_library(animation: Animation) -> StringName const`: Returns the key for the `AnimationLibrary` that contains `animation` or an empty `StringName` if not found.
- `get_animation(name: StringName) -> Animation const`: Returns the `Animation` with the key `name`. If the animation does not exist, `null` is returned and an error is logged.
- `get_animation_library(name: StringName) -> AnimationLibrary const`: Returns the first `AnimationLibrary` with key `name` or `null` if not found.
- `get_animation_library_list() -> StringName[] const`: Returns the list of stored library keys.
- `get_animation_list() -> PackedStringArray const`: Returns the list of stored animation keys.
- `get_root_motion_position() -> Vector3 const`: Retrieve the motion delta of position with the `root_motion_track` as a `Vector3` that can be used elsewhere.
- `get_root_motion_position_accumulator() -> Vector3 const`: Retrieve the blended value of the position tracks with the `root_motion_track` as a `Vector3` that can be used elsewhere.
- `get_root_motion_rotation() -> Quaternion const`: Retrieve the motion delta of rotation with the `root_motion_track` as a `Quaternion` that can be used elsewhere.
- `get_root_motion_rotation_accumulator() -> Quaternion const`: Retrieve the blended value of the rotation tracks with the `root_motion_track` as a `Quaternion` that can be used elsewhere.
- `get_root_motion_scale() -> Vector3 const`: Retrieve the motion delta of scale with the `root_motion_track` as a `Vector3` that can be used elsewhere.
- `get_root_motion_scale_accumulator() -> Vector3 const`: Retrieve the blended value of the scale tracks with the `root_motion_track` as a `Vector3` that can be used elsewhere.
- `has_animation(name: StringName) -> bool const`: Returns `true` if the `AnimationMixer` stores an `Animation` with key `name`.
- `has_animation_library(name: StringName) -> bool const`: Returns `true` if the `AnimationMixer` stores an `AnimationLibrary` with key `name`.
- `remove_animation_library(name: StringName) -> void`: Removes the `AnimationLibrary` associated with the key `name`.
- `rename_animation_library(name: StringName, newname: StringName) -> void`: Moves the `AnimationLibrary` associated with the key `name` to the key `newname`.

## Signals

- `animation_finished(anim_name: StringName)`: Notifies when an animation finished playing.
- `animation_libraries_updated()`: Notifies when the animation libraries have changed.
- `animation_list_changed()`: Notifies when an animation list is changed.
- `animation_started(anim_name: StringName)`: Notifies when an animation starts playing.
- `caches_cleared()`: Notifies when the caches have been cleared, either automatically, or manually via `clear_caches`.
- `mixer_applied()` *(since 4.3)*: Notifies when the blending result related have been applied to the target objects.
- `mixer_updated()`: Notifies when the property related process have been updated.

## Constants

- `ANIMATION_CALLBACK_MODE_PROCESS_PHYSICS = 0 [AnimationCallbackModeProcess]`: Process animation during physics frames (see `Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS`). This is especially useful when animating physics bodies.
- `ANIMATION_CALLBACK_MODE_PROCESS_IDLE = 1 [AnimationCallbackModeProcess]`: Process animation during process frames (see `Node.NOTIFICATION_INTERNAL_PROCESS`).
- `ANIMATION_CALLBACK_MODE_PROCESS_MANUAL = 2 [AnimationCallbackModeProcess]`: Do not process animation. Use `advance` to process the animation manually.
- `ANIMATION_CALLBACK_MODE_METHOD_DEFERRED = 0 [AnimationCallbackModeMethod]`: Batch method calls during the animation process, then do the calls after events are processed. This avoids bugs involving deleting nodes or modifying the AnimationPlayer while playing.
- `ANIMATION_CALLBACK_MODE_METHOD_IMMEDIATE = 1 [AnimationCallbackModeMethod]`: Make method calls immediately when reached in the animation.
- `ANIMATION_CALLBACK_MODE_DISCRETE_DOMINANT = 0 [AnimationCallbackModeDiscrete]` *(since 4.3)*: An `Animation.UPDATE_DISCRETE` track value takes precedence when blending `Animation.UPDATE_CONTINUOUS` or `Animation.UPDATE_CAPTURE` track values and `Animation.UPDATE_DISCRETE` track values.
- `ANIMATION_CALLBACK_MODE_DISCRETE_RECESSIVE = 1 [AnimationCallbackModeDiscrete]` *(since 4.3)*: An `Animation.UPDATE_CONTINUOUS` or `Animation.UPDATE_CAPTURE` track value takes precedence when blending the `Animation.UPDATE_CONTINUOUS` or `Animation.UPDATE_CAPTURE` track values and the `Animation.UPDATE_DISCRETE` track values. This is the default behavior for `AnimationPlayer`.
- `ANIMATION_CALLBACK_MODE_DISCRETE_FORCE_CONTINUOUS = 2 [AnimationCallbackModeDiscrete]` *(since 4.3)*: Always treat the `Animation.UPDATE_DISCRETE` track value as `Animation.UPDATE_CONTINUOUS` with `Animation.INTERPOLATION_NEAREST`. This is the default behavior for `AnimationTree`.

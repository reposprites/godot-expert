# AnimationPlayer (Godot 4.8)

Inherits: `AnimationMixer`

A node used for animation playback.

## Properties

- `assigned_animation: StringName`: If playing, the current animation's key, otherwise, the animation last played. When set, this changes the animation, but will not play it unless already playing. See also `current_animation`.
- `autoplay: StringName = &""`: The key of the animation to play when the scene loads.
- `clear_cache_on_stop: bool = true` *(since 4.8)*: If `true`, the animation track cache is cleared when the animation is stopped or the playback queue becomes empty. If `false`, the track cache is preserved, which can improve performance when animations are frequently started and stopped.
- `current_animation: StringName = &""`: The key of the currently playing animation. If no animation is playing, the property's value is an empty string. Changing this value does not restart the animation. See `play` for more information on playing animations.
- `current_animation_length: float`: The length (in seconds) of the currently playing animation.
- `current_animation_position: float`: The position (in seconds) of the currently playing animation.
- `movie_quit_on_finish: bool = false`: If `true` and the engine is running in Movie Maker mode (see `MovieWriter`), exits the engine with `SceneTree.quit` as soon as an animation is done playing in this `AnimationPlayer`. A message is printed when the engine quits for this reason.
- `playback_auto_capture: bool = true` *(since 4.3)*: If `true`, performs `AnimationMixer.capture` before playback automatically. This means just `play_with_capture` is executed with default arguments instead of `play`.
- `playback_auto_capture_duration: float = -1.0` *(since 4.3)*: See also `play_with_capture` and `AnimationMixer.capture`.
- `playback_auto_capture_ease_type: int = 0` *(since 4.3)*: The ease type of the capture interpolation. See also `Tween.EaseType`.
- `playback_auto_capture_transition_type: int = 0` *(since 4.3)*: The transition type of the capture interpolation. See also `Tween.TransitionType`.
- `playback_default_blend_time: float = 0.0`: The default time in which to blend animations. Ranges from 0 to 4096 with 0.01 precision.
- `speed_scale: float = 1.0`: The speed scaling ratio. For example, if this value is `1`, then the animation plays at normal speed. If it's `0.5`, then it plays at half speed. If it's `2`, then it plays at double speed.

## Methods

- `animation_get_next(animation_from: StringName) -> StringName const`: Returns the key of the animation which is queued to play after the `animation_from` animation.
- `animation_set_next(animation_from: StringName, animation_to: StringName) -> void`: Triggers the `animation_to` animation when the `animation_from` animation completes.
- `clear_queue() -> void`: Clears all queued, unplayed animations.
- `get_blend_time(animation_from: StringName, animation_to: StringName) -> float const`: Returns the blend time (in seconds) between two animations, referenced by their keys.
- `get_method_call_mode() -> int const` *(since 4.2)* **deprecated** Use `AnimationMixer.callback_mode_method` instead.: Returns the call mode used for "Call Method" tracks.
- `get_playing_speed() -> float const`: Returns the actual playing speed of current animation or `0` if not playing. This speed is the `speed_scale` property multiplied by `custom_speed` argument specified when calling the `play` method.
- `get_process_callback() -> int const` *(since 4.2)* **deprecated** Use `AnimationMixer.callback_mode_process` instead.: Returns the process notification in which to update animations.
- `get_queue() -> StringName[]`: Returns a list of the animation keys that are currently queued to play.
- `get_root() -> NodePath const` *(since 4.2)* **deprecated** Use `AnimationMixer.root_node` instead.: Returns the node which node path references will travel from.
- `get_section_end_time() -> float const` *(since 4.4)*: Returns the end time of the section currently being played.
- `get_section_start_time() -> float const` *(since 4.4)*: Returns the start time of the section currently being played.
- `has_section() -> bool const` *(since 4.4)*: Returns `true` if an animation is currently playing with a section.
- `is_animation_active() -> bool const` *(since 4.6)*: Returns `true` if the an animation is currently active. An animation is active if it was played by calling `play` and was not finished yet, or was stopped by calling `stop`.
- `is_playing() -> bool const`: Returns `true` if an animation is currently playing (even if `speed_scale` and/or `custom_speed` are `0`).
- `pause() -> void`: Pauses the currently playing animation. The `current_animation_position` will be kept and calling `play` or `play_backwards` without arguments or with the same animation name as `assigned_animation` will resume the animation.
- `play(name: StringName = &"", custom_blend: float = -1, custom_speed: float = 1.0, from_end: bool = false) -> void`: Plays the animation with key `name`. Custom blend times and speed can be set.
- `play_backwards(name: StringName = &"", custom_blend: float = -1) -> void`: Plays the animation with key `name` in reverse.
- `play_section(name: StringName = &"", start_time: float = -1, end_time: float = -1, custom_blend: float = -1, custom_speed: float = 1.0, from_end: bool = false) -> void` *(since 4.4)*: Plays the animation with key `name` and the section starting from `start_time` and ending on `end_time`. See also `play`.
- `play_section_backwards(name: StringName = &"", start_time: float = -1, end_time: float = -1, custom_blend: float = -1) -> void` *(since 4.4)*: Plays the animation with key `name` and the section starting from `start_time` and ending on `end_time` in reverse.
- `play_section_with_markers(name: StringName = &"", start_marker: StringName = &"", end_marker: StringName = &"", custom_blend: float = -1, custom_speed: float = 1.0, from_end: bool = false) -> void` *(since 4.4)*: Plays the animation with key `name` and the section starting from `start_marker` and ending on `end_marker`.
- `play_section_with_markers_backwards(name: StringName = &"", start_marker: StringName = &"", end_marker: StringName = &"", custom_blend: float = -1) -> void` *(since 4.4)*: Plays the animation with key `name` and the section starting from `start_marker` and ending on `end_marker` in reverse.
- `play_with_capture(name: StringName = &"", duration: float = -1.0, custom_blend: float = -1, custom_speed: float = 1.0, from_end: bool = false, trans_type: int = 0, ease_type: int = 0) -> void` *(since 4.3)*: See also `AnimationMixer.capture`.
- `queue(name: StringName) -> void`: Queues an animation for playback once the current animation and all previously queued animations are done.
- `reset_section() -> void` *(since 4.4)*: Resets the current section. Does nothing if a section has not been set.
- `seek(seconds: float, update: bool = false, update_only: bool = false) -> void`: Seeks the animation to the `seconds` point in time (in seconds). If `update` is `true`, the animation updates too, otherwise it updates at process time. Events between the current frame and `seconds` are skipped.
- `set_blend_time(animation_from: StringName, animation_to: StringName, sec: float) -> void`: Specifies a blend time (in seconds) between two animations, referenced by their keys.
- `set_method_call_mode(mode: int) -> void` *(since 4.2)* **deprecated** Use `AnimationMixer.callback_mode_method` instead.: Sets the call mode used for "Call Method" tracks.
- `set_process_callback(mode: int) -> void` *(since 4.2)* **deprecated** Use `AnimationMixer.callback_mode_process` instead.: Sets the process notification in which to update animations.
- `set_root(path: NodePath) -> void` *(since 4.2)* **deprecated** Use `AnimationMixer.root_node` instead.: Sets the node which node path references will travel from.
- `set_section(start_time: float = -1, end_time: float = -1) -> void` *(since 4.4)*: Changes the start and end times of the section being played. The current playback position will be clamped within the new section. See also `play_section`.
- `set_section_with_markers(start_marker: StringName = &"", end_marker: StringName = &"") -> void` *(since 4.4)*: Changes the start and end markers of the section being played. The current playback position will be clamped within the new section. See also `play_section_with_markers`.
- `stop(keep_state: bool = false) -> void`: Stops the currently playing animation. The animation position is reset to `0` and the `custom_speed` is reset to `1.0`. See also `pause`.

## Signals

- `animation_changed(old_name: StringName, new_name: StringName)`: Emitted when a queued animation plays after the previous animation finished. See also `AnimationPlayer.queue`.
- `current_animation_changed(anim_name: StringName)` *(since 4.2)*: Emitted when `current_animation` changes.

## Constants

- `ANIMATION_PROCESS_PHYSICS = 0 [AnimationProcessCallback]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_PHYSICS`.
- `ANIMATION_PROCESS_IDLE = 1 [AnimationProcessCallback]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_IDLE`.
- `ANIMATION_PROCESS_MANUAL = 2 [AnimationProcessCallback]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL`.
- `ANIMATION_METHOD_CALL_DEFERRED = 0 [AnimationMethodCallMode]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_METHOD_DEFERRED`.
- `ANIMATION_METHOD_CALL_IMMEDIATE = 1 [AnimationMethodCallMode]` **deprecated** See `AnimationMixer.ANIMATION_CALLBACK_MODE_METHOD_IMMEDIATE`.

## Removed (do NOT use, old AI training data may still suggest these)

- `_post_process_key_value(animation: Animation, track: int, value: Variant, object: Object, object_idx: int) -> Variant virtual const` (last seen in 4.1)
- `add_animation_library(name: StringName, library: AnimationLibrary) -> int` (last seen in 4.1)
- `advance(delta: float) -> void` (last seen in 4.1)
- `animation_finished(anim_name: StringName)` (last seen in 4.1)
- `animation_libraries_updated()` (last seen in 4.1)
- `animation_list_changed()` (last seen in 4.1)
- `animation_started(anim_name: StringName)` (last seen in 4.1)
- `audio_max_polyphony: int = 32` (last seen in 4.1)
- `caches_cleared()` (last seen in 4.1)
- `clear_caches() -> void` (last seen in 4.1)
- `find_animation(animation: Animation) -> StringName const` (last seen in 4.1)
- `find_animation_library(animation: Animation) -> StringName const` (last seen in 4.1)
- `get_animation(name: StringName) -> Animation const` (last seen in 4.1)
- `get_animation_library(name: StringName) -> AnimationLibrary const` (last seen in 4.1)
- `get_animation_library_list() -> StringName[] const` (last seen in 4.1)
- `get_animation_list() -> PackedStringArray const` (last seen in 4.1)
- `has_animation(name: StringName) -> bool const` (last seen in 4.1)
- `has_animation_library(name: StringName) -> bool const` (last seen in 4.1)
- `method_call_mode: int = 0` (last seen in 4.1)
- `playback_active: bool` (last seen in 4.1)
- `playback_process_mode: int = 1` (last seen in 4.1)
- `remove_animation_library(name: StringName) -> void` (last seen in 4.1)
- `rename_animation_library(name: StringName, newname: StringName) -> void` (last seen in 4.1)
- `reset_on_save: bool = true` (last seen in 4.1)
- `root_node: NodePath = NodePath("..")` (last seen in 4.1)

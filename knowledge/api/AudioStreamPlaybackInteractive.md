# AudioStreamPlaybackInteractive (Godot 4.8)

Inherits: `AudioStreamPlayback`
New in 4.3

Playback component of `AudioStreamInteractive`.

## Methods

- `get_current_clip_index() -> int const` *(since 4.4)*: Return the index of the currently playing clip. You can use this to get the name of the currently playing clip with `AudioStreamInteractive.get_clip_name`.
- `switch_to_clip(clip_index: int) -> void`: Switch to a clip (by index).
- `switch_to_clip_by_name(clip_name: StringName) -> void`: Switch to a clip (by name).

# AnimatedSprite2D (Godot 4.8)

Inherits: `Node2D`

Sprite node that contains multiple textures as frames to play for animation.

## Properties

- `animation: StringName = &"default"`: The current animation from the `sprite_frames` resource. If this value is changed, the `frame` counter and the `frame_progress` are reset.
- `autoplay: String = ""`: The key of the animation to play when the scene loads.
- `centered: bool = true`: If `true`, texture will be centered.
- `flip_h: bool = false`: If `true`, texture is flipped horizontally.
- `flip_v: bool = false`: If `true`, texture is flipped vertically.
- `frame: int = 0`: The displayed animation frame's index. Setting this property also resets `frame_progress`. If this is not desired, use `set_frame_and_progress`.
- `frame_progress: float = 0.0`: The progress value between `0.0` and `1.0` until the current frame transitions to the next frame. If the animation is playing backwards, the value transitions from `1.0` to `0.0`.
- `offset: Vector2 = Vector2(0, 0)`: The texture's drawing offset.
- `speed_scale: float = 1.0`: The speed scaling ratio. For example, if this value is `1`, then the animation plays at normal speed. If it's `0.5`, then it plays at half speed. If it's `2`, then it plays at double speed.
- `sprite_frames: SpriteFrames`: The `SpriteFrames` resource containing the animation(s). Allows you the option to load, edit, clear, make unique and save the states of the `SpriteFrames` resource.

## Methods

- `get_playing_speed() -> float const`: Returns the actual playing speed of current animation or `0` if not playing. This speed is the `speed_scale` property multiplied by `custom_speed` argument specified when calling the `play` method.
- `is_playing() -> bool const`: Returns `true` if an animation is currently playing (even if `speed_scale` and/or `custom_speed` are `0`).
- `pause() -> void`: Pauses the currently playing animation. The `frame` and `frame_progress` will be kept and calling `play` or `play_backwards` without arguments will resume the animation from the current playback position.
- `play(name: StringName = &"", custom_speed: float = 1.0, from_end: bool = false) -> void`: Plays the animation with key `name`. If `custom_speed` is negative and `from_end` is `true`, the animation will play backwards (which is equivalent to calling `play_backwards`).
- `play_backwards(name: StringName = &"") -> void`: Plays the animation with key `name` in reverse.
- `set_frame_and_progress(frame: int, progress: float) -> void`: Sets `frame` and `frame_progress` to the given values. Unlike setting `frame`, this method does not reset the `frame_progress` to `0.0` implicitly.
- `stop() -> void`: Stops the currently playing animation. The animation position is reset to `0` and the `custom_speed` is reset to `1.0`. See also `pause`.

## Signals

- `animation_changed()`: Emitted when `animation` changes.
- `animation_finished()`: Emitted when the animation reaches the end, or the start if it is played in reverse. When the animation finishes, it pauses the playback.
- `animation_looped()`: Emitted when the animation loops.
- `frame_changed()`: Emitted when `frame` changes.
- `sprite_frames_changed()`: Emitted when `sprite_frames` changes.

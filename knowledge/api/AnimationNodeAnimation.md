# AnimationNodeAnimation (Godot 4.8)

Inherits: `AnimationRootNode`

An input animation for an `AnimationNodeBlendTree`.

## Properties

- `advance_on_start: bool = false` *(since 4.4)*: If `true`, on receiving a request to play an animation from the start, the first frame is not drawn, but only processed, and playback starts from the next frame.
- `animation: StringName = &""`: Animation to use as an output. It is one of the animations provided by `AnimationTree.anim_player`.
- `loop_mode: int` *(since 4.3)*: If `use_custom_timeline` is `true`, override the loop settings of the original `Animation` resource with the value.
- `play_mode: int = 0`: Determines the playback direction of the animation.
- `start_offset: float` *(since 4.3)*: If `use_custom_timeline` is `true`, offset the start position of the animation.
- `stretch_time_scale: bool` *(since 4.3)*: If `true`, scales the time so that the length specified in `timeline_length` is one cycle.
- `timeline_length: float` *(since 4.3)*: The length of the custom timeline.
- `use_custom_timeline: bool = false` *(since 4.3)*: If `true`, `AnimationNode` provides an animation based on the `Animation` resource with some parameters adjusted.

## Constants

- `PLAY_MODE_FORWARD = 0 [PlayMode]`: Plays animation in forward direction.
- `PLAY_MODE_BACKWARD = 1 [PlayMode]`: Plays animation in backward direction.

# AnimationNodeTransition (Godot 4.8)

Inherits: `AnimationNodeSync`

A transition within an `AnimationTree` connecting two `AnimationNode`s.

## Properties

- `allow_transition_to_self: bool = false`: If `true`, allows transition to the self state. When the reset option is enabled in input, the animation is restarted. If `false`, nothing happens on the transition to the self state.
- `input_count: int = 0`: The number of enabled input ports for this animation node.
- `xfade_curve: Curve`: Determines how cross-fading between animations is eased. If empty, the transition will be linear. Should be a unit `Curve`.
- `xfade_time: float = 0.0`: Cross-fading time (in seconds) between each animation connected to the inputs.

## Methods

- `is_input_loop_broken_at_end(input: int) -> bool const` *(since 4.3)*: Returns whether the animation breaks the loop at the end of the loop cycle for transition.
- `is_input_reset(input: int) -> bool const`: Returns whether the animation restarts when the animation transitions from the other animation.
- `is_input_set_as_auto_advance(input: int) -> bool const`: Returns `true` if auto-advance is enabled for the given `input` index.
- `set_input_as_auto_advance(input: int, enable: bool) -> void`: Enables or disables auto-advance for the given `input` index. If enabled, state changes to the next input after playing the animation once. If enabled for the last input state, it loops to the first.
- `set_input_break_loop_at_end(input: int, enable: bool) -> void` *(since 4.3)*: If `true`, breaks the loop at the end of the loop cycle for transition, even if the animation is looping.
- `set_input_reset(input: int, enable: bool) -> void`: If `true`, the destination animation is restarted when the animation transitions.

# AnimationNodeStateMachineTransition (Godot 4.8)

Inherits: `Resource`

A transition within an `AnimationNodeStateMachine` connecting two `AnimationRootNode`s.

## Properties

- `advance_condition: StringName = &""`: Turn on auto advance when this condition is set. The provided name will become a boolean parameter on the `AnimationTree` that can be controlled from code (see `Using AnimationTree`). For example, if `AnimationTree.tree_root` is an `AnimationNodeStateMachine` and `advance_condition` is set to `"idle"`:
- `advance_expression: String = ""`: Use an expression as a condition for state machine transitions. It is possible to create complex animation advance conditions for switching between states and gives much greater flexibility for creating complex state machines by directly interfacing with the script code.
- `advance_mode: int = 1`: Determines whether the transition should be disabled, enabled when using `AnimationNodeStateMachinePlayback.travel`, or traversed automatically if the `advance_condition` and `advance_expression` checks are `true` (if assigned).
- `break_loop_at_end: bool = false` *(since 4.3)*: If `true`, breaks the loop at the end of the loop cycle for transition, even if the animation is looping.
- `priority: int = 1`: Lower priority transitions are preferred when travelling through the tree via `AnimationNodeStateMachinePlayback.travel` or `advance_mode` is set to `ADVANCE_MODE_AUTO`.
- `reset: bool = true`: If `true`, the destination animation is played back from the beginning when switched.
- `switch_mode: int = 0`: The transition type.
- `xfade_curve: Curve`: Ease curve for better control over cross-fade between this state and the next. Should be a unit `Curve`.
- `xfade_time: float = 0.0`: The time to cross-fade between this state and the next.

## Signals

- `advance_condition_changed()`: Emitted when `advance_condition` is changed.

## Constants

- `SWITCH_MODE_IMMEDIATE = 0 [SwitchMode]`: Switch to the next state immediately. The current state will end and blend into the beginning of the new one.
- `SWITCH_MODE_SYNC = 1 [SwitchMode]`: Switch to the next state immediately, but will seek the new state to the playback position of the old state.
- `SWITCH_MODE_AT_END = 2 [SwitchMode]`: Wait for the current state playback to end, then switch to the beginning of the next state animation.
- `ADVANCE_MODE_DISABLED = 0 [AdvanceMode]`: Don't use this transition.
- `ADVANCE_MODE_ENABLED = 1 [AdvanceMode]`: Only use this transition during `AnimationNodeStateMachinePlayback.travel`.
- `ADVANCE_MODE_AUTO = 2 [AdvanceMode]`: Automatically use this transition if the `advance_condition` and `advance_expression` checks are `true` (if assigned).

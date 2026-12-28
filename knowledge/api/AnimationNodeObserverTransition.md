# AnimationNodeObserverTransition (Godot 4.8)

Inherits: `AnimationNodeObserver`
New in 4.8

Observer for events from `AnimationNodeTransition` instances.

## Signals

- `state_finished(state: String)`: Emitted when transitioning out of a state. If crossfade time is greater than zero, emits when the crossfade finishes. Otherwise, emits immediately before `state_started` emits for the new state.
- `state_started(state: String)`: Emitted when a transition to a new state starts.

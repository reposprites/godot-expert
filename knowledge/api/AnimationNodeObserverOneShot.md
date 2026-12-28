# AnimationNodeObserverOneShot (Godot 4.8)

Inherits: `AnimationNodeObserver`
New in 4.8

Observer for events from `AnimationNodeOneShot` instances.

## Signals

- `fade_in_finished()`: Emitted when the one-shot has finished fading in. Only emitted if fade-in time is greater than zero.
- `fade_out_started()`: Emitted when the one-shot has started fading out. Only emitted if fade-out time is greater than zero.
- `finished()`: Emitted when the one-shot has finished.
- `started()`: Emitted when the one-shot has started.

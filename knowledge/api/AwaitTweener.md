# AwaitTweener (Godot 4.8)

Inherits: `Tweener`
New in 4.7

Awaits a specified signal.

## Methods

- `set_timeout(timeout: float) -> AwaitTweener`: Sets the maximum time an `AwaitTweener` can wait for the signal. Can be used as a safeguard for signals that may never be emitted. If not specified, the tweener will wait indefinitely.

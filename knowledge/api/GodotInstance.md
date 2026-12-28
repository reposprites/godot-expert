# GodotInstance (Godot 4.8)

Inherits: `Object`
New in 4.6

Provides access to an embedded Godot instance.

## Methods

- `focus_in() -> void`: Notifies the instance that it is now in focus.
- `focus_out() -> void`: Notifies the instance that it is now not in focus.
- `is_started() -> bool`: Returns `true` if this instance has been fully started.
- `iteration() -> bool`: Runs a single iteration of the main loop. Returns `true` if the engine is attempting to quit.
- `pause() -> void`: Notifies the instance that it is going to be paused.
- `resume() -> void`: Notifies the instance that it is being resumed.
- `start() -> bool`: Finishes this instance's startup sequence. Returns `true` on success.

# AudioListener2D (Godot 4.8)

Inherits: `Node2D`

Overrides the location sounds are heard from.

## Methods

- `clear_current() -> void`: Disables the `AudioListener2D`. If it's not set as current, this method will have no effect.
- `is_current() -> bool const`: Returns `true` if this `AudioListener2D` is currently active.
- `make_current() -> void`: Makes the `AudioListener2D` active, setting it as the hearing point for the sounds. If there is already another active `AudioListener2D`, it will be disabled.

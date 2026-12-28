# XRController3D (Godot 4.8)

Inherits: `XRNode3D`

A 3D node representing a spatially-tracked controller.

## Methods

- `get_float(name: StringName) -> float const`: Returns a numeric value for the input with the given `name`. This is used for triggers and grip sensors.
- `get_input(name: StringName) -> Variant const`: Returns a `Variant` for the input with the given `name`. This works for any input type, the variant will be typed according to the actions configuration.
- `get_tracker_hand() -> int const`: Returns the hand holding this controller, if known.
- `get_vector2(name: StringName) -> Vector2 const`: Returns a `Vector2` for the input with the given `name`. This is used for thumbsticks and thumbpads found on many controllers.
- `is_button_pressed(name: StringName) -> bool const`: Returns `true` if the button with the given `name` is pressed.

## Signals

- `button_pressed(action_name: String)`: Emitted when a button on this controller is pressed.
- `button_released(action_name: String)`: Emitted when a button on this controller is released.
- `input_float_changed(action_name: String, value: float)`: Emitted when a trigger or similar input on this controller changes value.
- `input_vector2_changed(action_name: String, value: Vector2)`: Emitted when a thumbstick or thumbpad on this controller is moved.
- `profile_changed(role: String)` *(since 4.3)*: Emitted when the interaction profile on this controller is changed.

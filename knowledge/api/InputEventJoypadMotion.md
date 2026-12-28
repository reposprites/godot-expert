# InputEventJoypadMotion (Godot 4.8)

Inherits: `InputEvent`

Represents axis motions (such as joystick or analog triggers) from a gamepad.

## Properties

- `axis: int = 0`: Axis identifier.
- `axis_value: float = 0.0`: Current position of the joystick on the given axis. The value ranges from `-1.0` to `1.0`. A value of `0` means the axis is in its resting position.

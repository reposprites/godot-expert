# InputEventJoypadButton (Godot 4.8)

Inherits: `InputEvent`

Represents a gamepad button being pressed or released.

## Properties

- `button_index: int = 0`: Button identifier. One of the `JoyButton` button constants.
- `pressed: bool = false`: If `true`, the button's state is pressed. If `false`, the button's state is released.
- `pressure: float = 0.0` **deprecated** This property is never set by the engine and is always `0`.

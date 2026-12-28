# InputEventScreenTouch (Godot 4.8)

Inherits: `InputEventFromWindow`

Represents a screen touch event.

## Properties

- `canceled: bool = false` *(since 4.1)*: If `true`, the touch event has been canceled.
- `double_tap: bool = false`: If `true`, the touch's state is a double tap.
- `index: int = 0`: The touch index in the case of a multi-touch event. One index = one finger.
- `long_press: bool = false` *(since 4.8)*: If `true`, the touch's state is a long press.
- `position: Vector2 = Vector2(0, 0)`: The touch position in the viewport the node is in, using the coordinate system of this viewport.
- `pressed: bool = false`: If `true`, the touch's state is pressed. If `false`, the touch's state is released.

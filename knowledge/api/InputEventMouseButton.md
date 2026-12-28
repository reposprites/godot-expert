# InputEventMouseButton (Godot 4.8)

Inherits: `InputEventMouse`

Represents a mouse button being pressed or released.

## Properties

- `button_index: int = 0`: The mouse button identifier, one of the `MouseButton` button or button wheel constants.
- `canceled: bool = false` *(since 4.1)*: If `true`, the mouse button event has been canceled.
- `double_click: bool = false`: If `true`, the mouse button's state is a double-click.
- `factor: float = 1.0`: The amount (or delta) of the event. When used for high-precision scroll events, this indicates the scroll amount (vertical or horizontal). This is only supported on some platforms; the reported sensitivity varies depending on the platform. May be `0` if not supported.
- `pressed: bool = false`: If `true`, the mouse button's state is pressed. If `false`, the mouse button's state is released.

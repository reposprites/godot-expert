# InputEventMouseMotion (Godot 4.8)

Inherits: `InputEventMouse`

Represents a mouse or a pen movement.

## Properties

- `pen_inverted: bool = false`: Returns `true` when using the eraser end of a stylus pen.
- `pressure: float = 0.0`: Represents the pressure the user puts on the pen. Ranges from `0.0` to `1.0`.
- `relative: Vector2 = Vector2(0, 0)`: The mouse position relative to the previous position (position at the last frame).
- `screen_relative: Vector2 = Vector2(0, 0)` *(since 4.3)*: The unscaled mouse position relative to the previous position in the coordinate system of the screen (position at the last frame).
- `screen_velocity: Vector2 = Vector2(0, 0)` *(since 4.3)*: The unscaled mouse velocity in pixels per second in screen coordinates. This velocity is `not` scaled according to the content scale factor or calls to `InputEvent.xformed_by`.
- `tilt: Vector2 = Vector2(0, 0)`: Represents the angles of tilt of the pen. Positive X-coordinate value indicates a tilt to the right. Positive Y-coordinate value indicates a tilt toward the user. Ranges from `-1.0` to `1.0` for both axes.
- `velocity: Vector2 = Vector2(0, 0)`: The mouse velocity in pixels per second.

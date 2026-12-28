# InputEventScreenDrag (Godot 4.8)

Inherits: `InputEventFromWindow`

Represents a screen drag event.

## Properties

- `index: int = 0`: The drag event index in the case of a multi-drag event.
- `pen_inverted: bool = false`: Returns `true` when using the eraser end of a stylus pen.
- `position: Vector2 = Vector2(0, 0)`: The drag position in the viewport the node is in, using the coordinate system of this viewport.
- `pressure: float = 0.0`: Represents the pressure the user puts on the pen. Ranges from `0.0` to `1.0`.
- `relative: Vector2 = Vector2(0, 0)`: The drag position relative to the previous position (position at the last frame).
- `screen_relative: Vector2 = Vector2(0, 0)` *(since 4.3)*: The unscaled drag position relative to the previous position in screen coordinates (position at the last frame). This position is `not` scaled according to the content scale factor or calls to `InputEvent.xformed_by`. This should be preferred over `relative` for touch aiming regardless of the project's stretch mode.
- `screen_velocity: Vector2 = Vector2(0, 0)` *(since 4.3)*: The unscaled drag velocity in pixels per second in screen coordinates. This velocity is `not` scaled according to the content scale factor or calls to `InputEvent.xformed_by`. This should be preferred over `velocity` for touch aiming regardless of the project's stretch mode.
- `tilt: Vector2 = Vector2(0, 0)`: Represents the angles of tilt of the pen. Positive X-coordinate value indicates a tilt to the right. Positive Y-coordinate value indicates a tilt toward the user. Ranges from `-1.0` to `1.0` for both axes.
- `velocity: Vector2 = Vector2(0, 0)`: The drag velocity.

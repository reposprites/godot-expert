# VirtualJoystick (Godot 4.8)

Inherits: `Control`
New in 4.7

A virtual joystick control for touchscreen devices.

## Properties

- `action_down: StringName = &"ui_down"`: The action to trigger when the joystick is moved down.
- `action_left: StringName = &"ui_left"`: The action to trigger when the joystick is moved left.
- `action_right: StringName = &"ui_right"`: The action to trigger when the joystick is moved right.
- `action_up: StringName = &"ui_up"`: The action to trigger when the joystick is moved up.
- `clampzone_ratio: float = 1.0`: The multiplier applied to the joystick's radius that defines the clamp zone.
- `deadzone_ratio: float = 0.0`: The ratio of the joystick size that defines the joystick deadzone. The joystick tip must move beyond this ratio before being considered active.
- `initial_offset_ratio: Vector2 = Vector2(0.5, 0.5)`: The initial position of the joystick as a ratio of the control's size. `(0, 0)` is top-left and `(1, 1)` is bottom-right.
- `joystick_mode: int = 0`: The joystick mode to use.
- `joystick_size: float = 100.0`: The size of the joystick in pixels.
- `tip_size: float = 50.0`: The size of the joystick tip in pixels.
- `visibility_mode: int = 0`: The visibility mode to use.

## Signals

- `flick_canceled()`: Emitted when the tip enters the deadzone after being outside of it.
- `flicked(input_vector: Vector2)`: Emitted when the tip moved outside the deadzone and the joystick is released. The `input_vector` contains the last input direction and strength before release. Its length is between `0.0` and `1.0`.
- `pressed()`: Emitted when the joystick is pressed.
- `released(input_vector: Vector2)`: Emitted when the joystick is released. The `input_vector` is the final input direction and strength, with a length between `0.0` and `1.0`.
- `tapped()`: Emitted when the joystick is released without moving the tip.

## Constants

- `JOYSTICK_FIXED = 0 [JoystickMode]`: The joystick doesn't move.
- `JOYSTICK_DYNAMIC = 1 [JoystickMode]`: The joystick is moved to the initial touch position as long as it's within the joystick's bounds. It moves back to its original position when released.
- `JOYSTICK_FOLLOWING = 2 [JoystickMode]`: The joystick is moved to the initial touch position as long as it's within the joystick's bounds. It will follow the touch input if it goes outside the joystick's range. It moves back to its original position when released.
- `VISIBILITY_ALWAYS = 0 [VisibilityMode]`: The joystick is always visible.
- `VISIBILITY_WHEN_TOUCHED = 1 [VisibilityMode]`: The joystick is only visible when being touched.

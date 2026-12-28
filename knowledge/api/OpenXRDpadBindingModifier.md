# OpenXRDpadBindingModifier (Godot 4.8)

Inherits: `OpenXRIPBindingModifier`
New in 4.4

The DPad binding modifier converts an axis input to a dpad output.

## Properties

- `action_set: OpenXRActionSet`: Action set for which this dpad binding modifier is active.
- `center_region: float = 0.1`: Center region in which our center position of our dpad return `true`.
- `input_path: String = ""`: Input path for this dpad binding modifier.
- `is_sticky: bool = false`: If `false`, when the joystick enters a new dpad zone this becomes `true`.
- `off_haptic: OpenXRHapticBase`: Haptic pulse to emit when the user releases the input.
- `on_haptic: OpenXRHapticBase`: Haptic pulse to emit when the user presses the input.
- `threshold: float = 0.6`: When our input value is equal or larger than this value, our dpad in that direction becomes `true`. It stays `true` until it falls under the `threshold_released` value.
- `threshold_released: float = 0.4`: When our input value falls below this, our output becomes `false`.
- `wedge_angle: float = 1.5707964`: The angle of each wedge that identifies the 4 directions of the emulated dpad.

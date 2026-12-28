# OpenXRHapticVibration (Godot 4.8)

Inherits: `OpenXRHapticBase`
New in 4.4

Vibration haptic feedback.

## Properties

- `amplitude: float = 1.0`: The amplitude of the pulse between `0.0` and `1.0`.
- `duration: int = -1`: The duration of the pulse in nanoseconds. Use `-1` for a minimum duration pulse for the current XR runtime.
- `frequency: float = 0.0`: The frequency of the pulse in Hz. `0.0` will let the XR runtime chose an optimal frequency for the device used.

# PinJoint2D (Godot 4.8)

Inherits: `Joint2D`

A physics joint that attaches two 2D physics bodies at a single point, allowing them to freely rotate.

## Properties

- `angular_limit_enabled: bool = false` *(since 4.2)*: If `true`, the pin maximum and minimum rotation, defined by `angular_limit_lower` and `angular_limit_upper` are applied.
- `angular_limit_lower: float = 0.0` *(since 4.2)*: The minimum rotation. Only active if `angular_limit_enabled` is `true`.
- `angular_limit_upper: float = 0.0` *(since 4.2)*: The maximum rotation. Only active if `angular_limit_enabled` is `true`.
- `motor_enabled: bool = false` *(since 4.2)*: When activated, a motor turns the pin.
- `motor_target_velocity: float = 0.0` *(since 4.2)*: Target speed for the motor. In radians per second.
- `softness: float = 0.0`: The higher this value, the more the bond to the pinned partner can flex.

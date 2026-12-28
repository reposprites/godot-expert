# HingeJoint3D (Godot 4.8)

Inherits: `Joint3D`

A physics joint that restricts the rotation of a 3D physics body around an axis relative to another physics body.

## Properties

- `angular_limit/bias: float = 0.3`: The speed with which the rotation across the axis perpendicular to the hinge gets corrected.
- `angular_limit/enable: bool = false`: If `true`, the hinges maximum and minimum rotation, defined by `angular_limit/lower` and `angular_limit/upper` has effects.
- `angular_limit/lower: float = -1.5707964`: The minimum rotation. Only active if `angular_limit/enable` is `true`.
- `angular_limit/relaxation: float = 1.0`: The lower this value, the more the rotation gets slowed down.
- `angular_limit/softness: float = 0.9` **deprecated** This property is never set by the engine and is kept for compatibility purposes.
- `angular_limit/upper: float = 1.5707964`: The maximum rotation. Only active if `angular_limit/enable` is `true`.
- `motor/enable: bool = false`: When activated, a motor turns the hinge.
- `motor/max_impulse: float = 1.0`: Maximum acceleration for the motor.
- `motor/target_velocity: float = 1.0`: Target speed for the motor.
- `params/bias: float = 0.3`: The speed with which the two bodies get pulled together when they move in different directions.

## Methods

- `get_flag(flag: int) -> bool const`: Returns the value of the specified flag.
- `get_param(param: int) -> float const`: Returns the value of the specified parameter.
- `set_flag(flag: int, enabled: bool) -> void`: If `true`, enables the specified flag.
- `set_param(param: int, value: float) -> void`: Sets the value of the specified parameter.

## Constants

- `PARAM_BIAS = 0 [Param]`: The speed with which the two bodies get pulled together when they move in different directions.
- `PARAM_LIMIT_UPPER = 1 [Param]`: The maximum rotation. Only active if `angular_limit/enable` is `true`.
- `PARAM_LIMIT_LOWER = 2 [Param]`: The minimum rotation. Only active if `angular_limit/enable` is `true`.
- `PARAM_LIMIT_BIAS = 3 [Param]`: The speed with which the rotation across the axis perpendicular to the hinge gets corrected.
- `PARAM_LIMIT_SOFTNESS = 4 [Param]` **deprecated** This property is never used by the engine and is kept for compatibility purpose.
- `PARAM_LIMIT_RELAXATION = 5 [Param]`: The lower this value, the more the rotation gets slowed down.
- `PARAM_MOTOR_TARGET_VELOCITY = 6 [Param]`: Target speed for the motor.
- `PARAM_MOTOR_MAX_IMPULSE = 7 [Param]`: Maximum acceleration for the motor.
- `PARAM_MAX = 8 [Param]`: Represents the size of the `Param` enum.
- `FLAG_USE_LIMIT = 0 [Flag]`: If `true`, the hinges maximum and minimum rotation, defined by `angular_limit/lower` and `angular_limit/upper` has effects.
- `FLAG_ENABLE_MOTOR = 1 [Flag]`: When activated, a motor turns the hinge.
- `FLAG_MAX = 2 [Flag]`: Represents the size of the `Flag` enum.

# ConeTwistJoint3D (Godot 4.8)

Inherits: `Joint3D`

A physics joint that connects two 3D physics bodies in a way that simulates a ball-and-socket joint.

## Properties

- `bias: float = 0.3`: The speed with which the swing or twist will take place.
- `relaxation: float = 1.0`: Defines, how fast the swing- and twist-speed-difference on both sides gets synced.
- `softness: float = 0.8`: The ease with which the joint starts to twist. If it's too low, it takes more force to start twisting the joint.
- `swing_span: float = 0.7853982`: Swing is rotation from side to side, around the axis perpendicular to the twist axis.
- `twist_span: float = 3.1415927`: Twist is the rotation around the twist axis, this value defined how far the joint can twist.

## Methods

- `get_param(param: int) -> float const`: Returns the value of the specified parameter.
- `set_param(param: int, value: float) -> void`: Sets the value of the specified parameter.

## Constants

- `PARAM_SWING_SPAN = 0 [Param]`: Swing is rotation from side to side, around the axis perpendicular to the twist axis.
- `PARAM_TWIST_SPAN = 1 [Param]`: Twist is the rotation around the twist axis, this value defined how far the joint can twist.
- `PARAM_BIAS = 2 [Param]`: The speed with which the swing or twist will take place.
- `PARAM_SOFTNESS = 3 [Param]`: The ease with which the joint starts to twist. If it's too low, it takes more force to start twisting the joint.
- `PARAM_RELAXATION = 4 [Param]`: Defines, how fast the swing- and twist-speed-difference on both sides gets synced.
- `PARAM_MAX = 5 [Param]`: Represents the size of the `Param` enum.

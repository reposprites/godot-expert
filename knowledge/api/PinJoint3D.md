# PinJoint3D (Godot 4.8)

Inherits: `Joint3D`

A physics joint that attaches two 3D physics bodies at a single point, allowing them to freely rotate.

## Properties

- `params/bias: float = 0.3`: The force with which the pinned objects stay in positional relation to each other. The higher, the stronger.
- `params/damping: float = 1.0`: The force with which the pinned objects stay in velocity relation to each other. The higher, the stronger.
- `params/impulse_clamp: float = 0.0`: If above 0, this value is the maximum value for an impulse that this Joint3D produces.

## Methods

- `get_param(param: int) -> float const`: Returns the value of the specified parameter.
- `set_param(param: int, value: float) -> void`: Sets the value of the specified parameter.

## Constants

- `PARAM_BIAS = 0 [Param]`: The force with which the pinned objects stay in positional relation to each other. The higher, the stronger.
- `PARAM_DAMPING = 1 [Param]`: The force with which the pinned objects stay in velocity relation to each other. The higher, the stronger.
- `PARAM_IMPULSE_CLAMP = 2 [Param]`: If above 0, this value is the maximum value for an impulse that this Joint3D produces.

# SliderJoint3D (Godot 4.8)

Inherits: `Joint3D`

A physics joint that restricts the movement of a 3D physics body along an axis relative to another physics body.

## Properties

- `angular_limit/damping: float = 0.0`: The amount of damping of the rotation when the limit is surpassed.
- `angular_limit/lower_angle: float = 0.0`: The lower limit of rotation in the slider.
- `angular_limit/restitution: float = 0.7`: The amount of restitution of the rotation when the limit is surpassed.
- `angular_limit/softness: float = 1.0`: A factor applied to the all rotation once the limit is surpassed.
- `angular_limit/upper_angle: float = 0.0`: The upper limit of rotation in the slider.
- `angular_motion/damping: float = 1.0`: The amount of damping of the rotation in the limits.
- `angular_motion/restitution: float = 0.7`: The amount of restitution of the rotation in the limits.
- `angular_motion/softness: float = 1.0`: A factor applied to the all rotation in the limits.
- `angular_ortho/damping: float = 1.0`: The amount of damping of the rotation across axes orthogonal to the slider.
- `angular_ortho/restitution: float = 0.7`: The amount of restitution of the rotation across axes orthogonal to the slider.
- `angular_ortho/softness: float = 1.0`: A factor applied to the all rotation across axes orthogonal to the slider.
- `linear_limit/damping: float = 1.0`: The amount of damping that happens once the limit defined by `linear_limit/lower_distance` and `linear_limit/upper_distance` is surpassed.
- `linear_limit/lower_distance: float = -1.0`: The minimum difference between the pivot points on their X axis before damping happens.
- `linear_limit/restitution: float = 0.7`: The amount of restitution once the limits are surpassed. The lower, the more velocity-energy gets lost.
- `linear_limit/softness: float = 1.0`: A factor applied to the movement across the slider axis once the limits get surpassed. The lower, the slower the movement.
- `linear_limit/upper_distance: float = 1.0`: The maximum difference between the pivot points on their X axis before damping happens.
- `linear_motion/damping: float = 0.0`: The amount of damping inside the slider limits.
- `linear_motion/restitution: float = 0.7`: The amount of restitution inside the slider limits.
- `linear_motion/softness: float = 1.0`: A factor applied to the movement across the slider axis as long as the slider is in the limits. The lower, the slower the movement.
- `linear_ortho/damping: float = 1.0`: The amount of damping when movement is across axes orthogonal to the slider.
- `linear_ortho/restitution: float = 0.7`: The amount of restitution when movement is across axes orthogonal to the slider.
- `linear_ortho/softness: float = 1.0`: A factor applied to the movement across axes orthogonal to the slider.

## Methods

- `get_param(param: int) -> float const`: Returns the value of the given parameter.
- `set_param(param: int, value: float) -> void`: Assigns `value` to the given parameter.

## Constants

- `PARAM_LINEAR_LIMIT_UPPER = 0 [Param]`: Constant for accessing `linear_limit/upper_distance`. The maximum difference between the pivot points on their X axis before damping happens.
- `PARAM_LINEAR_LIMIT_LOWER = 1 [Param]`: Constant for accessing `linear_limit/lower_distance`. The minimum difference between the pivot points on their X axis before damping happens.
- `PARAM_LINEAR_LIMIT_SOFTNESS = 2 [Param]`: Constant for accessing `linear_limit/softness`. A factor applied to the movement across the slider axis once the limits get surpassed. The lower, the slower the movement.
- `PARAM_LINEAR_LIMIT_RESTITUTION = 3 [Param]`: Constant for accessing `linear_limit/restitution`. The amount of restitution once the limits are surpassed. The lower, the more velocity-energy gets lost.
- `PARAM_LINEAR_LIMIT_DAMPING = 4 [Param]`: Constant for accessing `linear_limit/damping`. The amount of damping once the slider limits are surpassed.
- `PARAM_LINEAR_MOTION_SOFTNESS = 5 [Param]`: Constant for accessing `linear_motion/softness`. A factor applied to the movement across the slider axis as long as the slider is in the limits. The lower, the slower the movement.
- `PARAM_LINEAR_MOTION_RESTITUTION = 6 [Param]`: Constant for accessing `linear_motion/restitution`. The amount of restitution inside the slider limits.
- `PARAM_LINEAR_MOTION_DAMPING = 7 [Param]`: Constant for accessing `linear_motion/damping`. The amount of damping inside the slider limits.
- `PARAM_LINEAR_ORTHOGONAL_SOFTNESS = 8 [Param]`: Constant for accessing `linear_ortho/softness`. A factor applied to the movement across axes orthogonal to the slider.
- `PARAM_LINEAR_ORTHOGONAL_RESTITUTION = 9 [Param]`: Constant for accessing `linear_motion/restitution`. The amount of restitution when movement is across axes orthogonal to the slider.
- `PARAM_LINEAR_ORTHOGONAL_DAMPING = 10 [Param]`: Constant for accessing `linear_motion/damping`. The amount of damping when movement is across axes orthogonal to the slider.
- `PARAM_ANGULAR_LIMIT_UPPER = 11 [Param]`: Constant for accessing `angular_limit/upper_angle`. The upper limit of rotation in the slider.
- `PARAM_ANGULAR_LIMIT_LOWER = 12 [Param]`: Constant for accessing `angular_limit/lower_angle`. The lower limit of rotation in the slider.
- `PARAM_ANGULAR_LIMIT_SOFTNESS = 13 [Param]`: Constant for accessing `angular_limit/softness`. A factor applied to the all rotation once the limit is surpassed.
- `PARAM_ANGULAR_LIMIT_RESTITUTION = 14 [Param]`: Constant for accessing `angular_limit/restitution`. The amount of restitution of the rotation when the limit is surpassed.
- `PARAM_ANGULAR_LIMIT_DAMPING = 15 [Param]`: Constant for accessing `angular_limit/damping`. The amount of damping of the rotation when the limit is surpassed.
- `PARAM_ANGULAR_MOTION_SOFTNESS = 16 [Param]`: Constant for accessing `angular_motion/softness`. A factor applied to the all rotation in the limits.
- `PARAM_ANGULAR_MOTION_RESTITUTION = 17 [Param]`: Constant for accessing `angular_motion/restitution`. The amount of restitution of the rotation in the limits.
- `PARAM_ANGULAR_MOTION_DAMPING = 18 [Param]`: Constant for accessing `angular_motion/damping`. The amount of damping of the rotation in the limits.
- `PARAM_ANGULAR_ORTHOGONAL_SOFTNESS = 19 [Param]`: Constant for accessing `angular_ortho/softness`. A factor applied to the all rotation across axes orthogonal to the slider.
- `PARAM_ANGULAR_ORTHOGONAL_RESTITUTION = 20 [Param]`: Constant for accessing `angular_ortho/restitution`. The amount of restitution of the rotation across axes orthogonal to the slider.
- `PARAM_ANGULAR_ORTHOGONAL_DAMPING = 21 [Param]`: Constant for accessing `angular_ortho/damping`. The amount of damping of the rotation across axes orthogonal to the slider.
- `PARAM_MAX = 22 [Param]`: Represents the size of the `Param` enum.

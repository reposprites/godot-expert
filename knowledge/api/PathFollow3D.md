# PathFollow3D (Godot 4.8)

Inherits: `Node3D`

Point sampler for a `Path3D`.

## Properties

- `cubic_interp: bool = true`: If `true`, the position between two cached points is interpolated cubically, and linearly otherwise.
- `h_offset: float = 0.0`: The node's offset along the curve.
- `loop: bool = true`: If `true`, any offset outside the path's length will wrap around, instead of stopping at the ends. Use it for cyclic paths.
- `progress: float = 0.0`: The distance from the first vertex, measured in 3D units along the path. Changing this value sets this node's position to a point within the path.
- `progress_ratio: float = 0.0`: The distance from the first vertex, considering 0.0 as the first vertex and 1.0 as the last. This is just another way of expressing the progress within the path, as the progress supplied is multiplied internally by the path's length.
- `rotation_mode: int = 3`: Allows or forbids rotation on one or more axes, depending on the `RotationMode` constants being used.
- `tilt_enabled: bool = true`: If `true`, the tilt property of `Curve3D` takes effect.
- `use_model_front: bool = false` *(since 4.1)*: If `true`, the node moves on the travel path with orienting the +Z axis as forward. See also `Vector3.FORWARD` and `Vector3.MODEL_FRONT`.
- `v_offset: float = 0.0`: The node's offset perpendicular to the curve.

## Methods

- `correct_posture(transform: Transform3D, rotation_mode: int) -> Transform3D static`: Correct the `transform`. `rotation_mode` implicitly specifies how posture (forward, up and sideway direction) is calculated.

## Constants

- `ROTATION_NONE = 0 [RotationMode]`: Forbids the PathFollow3D to rotate.
- `ROTATION_Y = 1 [RotationMode]`: Allows the PathFollow3D to rotate in the Y axis only.
- `ROTATION_XY = 2 [RotationMode]`: Allows the PathFollow3D to rotate in both the X, and Y axes.
- `ROTATION_XYZ = 3 [RotationMode]`: Allows the PathFollow3D to rotate in any axis.
- `ROTATION_ORIENTED = 4 [RotationMode]`: Uses the up vector information in a `Curve3D` to enforce orientation. This rotation mode requires the `Path3D`'s `Curve3D.up_vector_enabled` property to be set to `true`.

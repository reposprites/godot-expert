# LookAtModifier3D (Godot 4.8)

Inherits: `SkeletonModifier3D`
New in 4.4

The `LookAtModifier3D` rotates a bone to look at a target.

## Properties

- `bone: int = -1`: Index of the `bone_name` in the parent `Skeleton3D`.
- `bone_name: String = ""`: The bone name of the `Skeleton3D` that the modification will operate on.
- `duration: float = 0.0`: The duration of the time-based interpolation. Interpolation is triggered at the following cases:
- `ease_type: int = 0`: The ease type of the time-based interpolation. See also `Tween.EaseType`.
- `forward_axis: int = 4`: The forward axis of the bone. This `SkeletonModifier3D` modifies the bone so that this axis points toward the `target_node`.
- `origin_bone: int`: Index of the `origin_bone_name` in the parent `Skeleton3D`.
- `origin_bone_name: String`: If `origin_from` is `ORIGIN_FROM_SPECIFIC_BONE`, the bone global pose position specified for this is used as origin.
- `origin_external_node: NodePath`: If `origin_from` is `ORIGIN_FROM_EXTERNAL_NODE`, the global position of the `Node3D` specified for this is used as origin.
- `origin_from: int = 0`: This value determines from what origin is retrieved for use in the calculation of the forward vector.
- `origin_offset: Vector3 = Vector3(0, 0, 0)`: The offset of the bone pose origin. Matching the origins by offset is useful for cases where multiple bones must always face the same direction, such as the eyes.
- `origin_safe_margin: float = 0.1`: If the target passes through too close to the origin than this value, time-based interpolation is used even if the target is within the angular limitations, to prevent the angular velocity from becoming too high.
- `primary_damp_threshold: float`: The threshold to start damping for `primary_limit_angle`. It provides non-linear (b-spline) interpolation, let it feel more resistance the more it rotate to the edge limit. This is useful for simulating the limits of human motion.
- `primary_limit_angle: float`: The limit angle of the primary rotation when `symmetry_limitation` is `true`, in radians.
- `primary_negative_damp_threshold: float`: The threshold to start damping for `primary_negative_limit_angle`.
- `primary_negative_limit_angle: float`: The limit angle of negative side of the primary rotation when `symmetry_limitation` is `false`, in radians.
- `primary_positive_damp_threshold: float`: The threshold to start damping for `primary_positive_limit_angle`.
- `primary_positive_limit_angle: float`: The limit angle of positive side of the primary rotation when `symmetry_limitation` is `false`, in radians.
- `primary_rotation_axis: int = 1`: The axis of the first rotation. This `SkeletonModifier3D` works by compositing the rotation by Euler angles to prevent to rotate the `forward_axis`.
- `relative: bool = false` *(since 4.6)*: The relative option. If `true`, the rotation is applied relative to the pose. If `false`, the rotation is applied relative to the rest. It means to replace the current pose with the `LookAtModifier3D`'s result.
- `secondary_damp_threshold: float`: The threshold to start damping for `secondary_limit_angle`.
- `secondary_limit_angle: float`: The limit angle of the secondary rotation when `symmetry_limitation` is `true`, in radians.
- `secondary_negative_damp_threshold: float`: The threshold to start damping for `secondary_negative_limit_angle`.
- `secondary_negative_limit_angle: float`: The limit angle of negative side of the secondary rotation when `symmetry_limitation` is `false`, in radians.
- `secondary_positive_damp_threshold: float`: The threshold to start damping for `secondary_positive_limit_angle`.
- `secondary_positive_limit_angle: float`: The limit angle of positive side of the secondary rotation when `symmetry_limitation` is `false`, in radians.
- `symmetry_limitation: bool`: If `true`, the limitations are spread from the bone symmetrically.
- `target_node: NodePath = NodePath("")`: The `NodePath` to the node that is the target for the look at modification. This node is what the modification will rotate the bone to.
- `transition_type: int = 0`: The transition type of the time-based interpolation. See also `Tween.TransitionType`.
- `use_angle_limitation: bool = false`: If `true`, limits the amount of rotation. For example, this helps to prevent a character's neck from rotating 360 degrees.
- `use_rest_for_limitation: bool` *(since 4.8)*: If `true`, the angle limitation and the rotation axes are applied based on the `Skeleton3D.get_bone_rest`.
- `use_secondary_rotation: bool = true`: If `true`, provides rotation by two axes.

## Methods

- `get_interpolation_remaining() -> float const`: Returns the remaining seconds of the time-based interpolation.
- `is_interpolating() -> bool const`: Returns `true` if time-based interpolation is running. If `false`, it is equivalent to `get_interpolation_remaining` returning `0.0`.
- `is_target_within_limitation() -> bool const`: Returns whether the target is within the angle limitations. It is useful for unsetting the `target_node` when the target is outside of the angle limitations.

## Constants

- `ORIGIN_FROM_SELF = 0 [OriginFrom]`: The bone rest position of the bone specified in `bone` is used as origin.
- `ORIGIN_FROM_SPECIFIC_BONE = 1 [OriginFrom]`: The bone global pose position of the bone specified in `origin_bone` is used as origin.
- `ORIGIN_FROM_EXTERNAL_NODE = 2 [OriginFrom]`: The global position of the `Node3D` specified in `origin_external_node` is used as origin.

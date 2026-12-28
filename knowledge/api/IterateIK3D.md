# IterateIK3D (Godot 4.8)

Inherits: `ChainIK3D`
New in 4.6

A `SkeletonModifier3D` to approach the goal by repeating small rotations.

## Properties

- `angular_delta_limit: float = 0.034906585`: The maximum amount each bone can rotate in a single iteration.
- `deterministic: bool = false`: If `false`, the result is calculated from the previous frame's `IterateIK3D` result as the initial state.
- `max_iterations: int = 4`: The number of iteration loops used by the IK solver to produce more accurate results.
- `min_distance: float = 0.001`: The minimum distance between the end bone and the target. If the distance is below this value, the IK solver stops any further iterations.
- `setting_count: int = 0`: The number of settings.

## Methods

- `get_joint_limitation(index: int, joint: int) -> JointLimitation3D const`: Returns the joint limitation at `joint` in the bone chain's joint list.
- `get_joint_limitation_right_axis(index: int, joint: int) -> int const`: Returns the joint limitation right axis at `joint` in the bone chain's joint list.
- `get_joint_limitation_right_axis_vector(index: int, joint: int) -> Vector3 const`: Returns the joint limitation right axis vector at `joint` in the bone chain's joint list.
- `get_joint_limitation_rotation_offset(index: int, joint: int) -> Quaternion const`: Returns the joint limitation rotation offset at `joint` in the bone chain's joint list.
- `get_joint_rotation_axis(index: int, joint: int) -> int const`: Returns the rotation axis at `joint` in the bone chain's joint list.
- `get_joint_rotation_axis_vector(index: int, joint: int) -> Vector3 const`: Returns the rotation axis vector for the specified joint in the bone chain. This vector represents the axis around which the joint can rotate. It is determined based on the rotation axis set for the joint.
- `get_target_node(index: int) -> NodePath const`: Returns the target node that the end bone is trying to reach.
- `is_joint_using_rest_for_limitation(index: int, joint: int) -> bool const` *(since 4.8)*: Returns whether the limitation at `joint` in the bone chain's joint list is applied based on the `Skeleton3D.get_bone_rest`.
- `set_joint_limitation(index: int, joint: int, limitation: JointLimitation3D) -> void`: Sets the joint limitation at `joint` in the bone chain's joint list.
- `set_joint_limitation_right_axis(index: int, joint: int, direction: int) -> void`: Sets the joint limitation right axis at `joint` in the bone chain's joint list.
- `set_joint_limitation_right_axis_vector(index: int, joint: int, vector: Vector3) -> void`: Sets the optional joint limitation right axis vector at `joint` in the bone chain's joint list.
- `set_joint_limitation_rotation_offset(index: int, joint: int, offset: Quaternion) -> void`: Sets the joint limitation rotation offset at `joint` in the bone chain's joint list.
- `set_joint_rotation_axis(index: int, joint: int, axis: int) -> void`: Sets the rotation axis at `joint` in the bone chain's joint list.
- `set_joint_rotation_axis_vector(index: int, joint: int, axis_vector: Vector3) -> void`: Sets the rotation axis vector for the specified joint in the bone chain.
- `set_joint_use_rest_for_limitation(index: int, joint: int, enabled: bool) -> void` *(since 4.8)*: Sets whether the limitation and the rotation axis at `joint` in the bone chain's joint list are applied based on the `Skeleton3D.get_bone_rest`. See also `set_joint_rotation_axis`.
- `set_target_node(index: int, target_node: NodePath) -> void`: Sets the target node that the end bone is trying to reach.

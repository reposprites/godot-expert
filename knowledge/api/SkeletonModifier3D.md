# SkeletonModifier3D (Godot 4.8)

Inherits: `Node3D`
New in 4.3

A node that may modify a Skeleton3D's bones.

## Properties

- `active: bool = true`: If `true`, the `SkeletonModifier3D` will be processing.
- `influence: float = 1.0`: Sets the influence of the modification.

## Methods

- `_process_modification() -> void virtual` **deprecated** Use `_process_modification_with_delta` instead.: Override this virtual method to implement a custom skeleton modifier. You should do things like get the `Skeleton3D`'s current pose and apply the pose here.
- `_process_modification_with_delta(delta: float) -> void virtual` *(since 4.5)*: Override this virtual method to implement a custom skeleton modifier. You should do things like get the `Skeleton3D`'s current pose and apply the pose here.
- `_skeleton_changed(old_skeleton: Skeleton3D, new_skeleton: Skeleton3D) -> void virtual` *(since 4.5)*: Called when the skeleton is changed.
- `_validate_bone_names() -> void virtual` *(since 4.5)*: Called when bone names and indices need to be validated, such as when entering the scene tree or changing skeleton.
- `get_skeleton() -> Skeleton3D const`: Returns the parent `Skeleton3D` node if it exists. Otherwise, returns `null`.

## Signals

- `modification_processed()`: Notifies when the modification have been finished.

## Constants

- `BONE_AXIS_PLUS_X = 0 [BoneAxis]` *(since 4.4)*: Enumerated value for the +X axis.
- `BONE_AXIS_MINUS_X = 1 [BoneAxis]` *(since 4.4)*: Enumerated value for the -X axis.
- `BONE_AXIS_PLUS_Y = 2 [BoneAxis]` *(since 4.4)*: Enumerated value for the +Y axis.
- `BONE_AXIS_MINUS_Y = 3 [BoneAxis]` *(since 4.4)*: Enumerated value for the -Y axis.
- `BONE_AXIS_PLUS_Z = 4 [BoneAxis]` *(since 4.4)*: Enumerated value for the +Z axis.
- `BONE_AXIS_MINUS_Z = 5 [BoneAxis]` *(since 4.4)*: Enumerated value for the -Z axis.
- `BONE_DIRECTION_PLUS_X = 0 [BoneDirection]` *(since 4.6)*: Enumerated value for the +X axis.
- `BONE_DIRECTION_MINUS_X = 1 [BoneDirection]` *(since 4.6)*: Enumerated value for the -X axis.
- `BONE_DIRECTION_PLUS_Y = 2 [BoneDirection]` *(since 4.6)*: Enumerated value for the +Y axis.
- `BONE_DIRECTION_MINUS_Y = 3 [BoneDirection]` *(since 4.6)*: Enumerated value for the -Y axis.
- `BONE_DIRECTION_PLUS_Z = 4 [BoneDirection]` *(since 4.6)*: Enumerated value for the +Z axis.
- `BONE_DIRECTION_MINUS_Z = 5 [BoneDirection]` *(since 4.6)*: Enumerated value for the -Z axis.
- `BONE_DIRECTION_FROM_PARENT = 6 [BoneDirection]` *(since 4.6)*: Enumerated value for the axis from a parent bone to the child bone.
- `SECONDARY_DIRECTION_NONE = 0 [SecondaryDirection]` *(since 4.6)*: Enumerated value for the case when the axis is undefined.
- `SECONDARY_DIRECTION_PLUS_X = 1 [SecondaryDirection]` *(since 4.6)*: Enumerated value for the +X axis.
- `SECONDARY_DIRECTION_MINUS_X = 2 [SecondaryDirection]` *(since 4.6)*: Enumerated value for the -X axis.
- `SECONDARY_DIRECTION_PLUS_Y = 3 [SecondaryDirection]` *(since 4.6)*: Enumerated value for the +Y axis.
- `SECONDARY_DIRECTION_MINUS_Y = 4 [SecondaryDirection]` *(since 4.6)*: Enumerated value for the -Y axis.
- `SECONDARY_DIRECTION_PLUS_Z = 5 [SecondaryDirection]` *(since 4.6)*: Enumerated value for the +Z axis.
- `SECONDARY_DIRECTION_MINUS_Z = 6 [SecondaryDirection]` *(since 4.6)*: Enumerated value for the -Z axis.
- `SECONDARY_DIRECTION_CUSTOM = 7 [SecondaryDirection]` *(since 4.6)*: Enumerated value for an optional axis.
- `ROTATION_AXIS_X = 0 [RotationAxis]` *(since 4.6)*: Enumerated value for the rotation of the X axis.
- `ROTATION_AXIS_Y = 1 [RotationAxis]` *(since 4.6)*: Enumerated value for the rotation of the Y axis.
- `ROTATION_AXIS_Z = 2 [RotationAxis]` *(since 4.6)*: Enumerated value for the rotation of the Z axis.
- `ROTATION_AXIS_ALL = 3 [RotationAxis]` *(since 4.6)*: Enumerated value for the unconstrained rotation.
- `ROTATION_AXIS_CUSTOM = 4 [RotationAxis]` *(since 4.6)*: Enumerated value for an optional rotation axis.

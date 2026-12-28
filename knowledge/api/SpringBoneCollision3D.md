# SpringBoneCollision3D (Godot 4.8)

Inherits: `Node3D`
New in 4.4

A base class of the collision that interacts with `SpringBoneSimulator3D`.

## Properties

- `bone: int = -1`: The index of the attached bone.
- `bone_name: String = ""`: The name of the attached bone.
- `physics_interpolation_mode: int = 2` *(since 4.8)*
- `position_offset: Vector3`: The offset of the position from `Skeleton3D`'s `bone` pose position.
- `rotation_offset: Quaternion`: The offset of the rotation from `Skeleton3D`'s `bone` pose rotation.

## Methods

- `get_skeleton() -> Skeleton3D const`: Get parent `Skeleton3D` node of the parent `SpringBoneSimulator3D` if found.

# BoneAttachment3D (Godot 4.8)

Inherits: `Node3D`

А node that dynamically copies or overrides the 3D transform of a bone in its parent `Skeleton3D`.

## Properties

- `bone_idx: int = -1`: The index of the attached bone.
- `bone_name: String = ""`: The name of the attached bone.
- `external_skeleton: NodePath` *(since 4.5)*: The `NodePath` to the external `Skeleton3D` node.
- `override_pose: bool = false`: Whether the `BoneAttachment3D` node will override the bone pose of the bone it is attached to. When set to `true`, the `BoneAttachment3D` node can change the pose of the bone. When set to `false`, the `BoneAttachment3D` will always be set to the bone's transform.
- `physics_interpolation_mode: int = 2` *(since 4.5)*
- `use_external_skeleton: bool = false` *(since 4.5)*: Whether the `BoneAttachment3D` node will use an external `Skeleton3D` node rather than attempting to use its parent node as the `Skeleton3D`. When set to `true`, the `BoneAttachment3D` node will use the external `Skeleton3D` node set in `external_skeleton`.

## Methods

- `get_skeleton() -> Skeleton3D` *(since 4.4)*: Returns the parent or external `Skeleton3D` node if it exists, otherwise returns `null`.
- `on_skeleton_update() -> void` *(since 4.3)*: A function that is called automatically when the `Skeleton3D` is updated. This function is where the `BoneAttachment3D` node updates its position so it is correctly bound when it is `not` set to override the bone pose.

## Removed (do NOT use, old AI training data may still suggest these)

- `get_external_skeleton() -> NodePath const` (last seen in 4.4)
- `get_use_external_skeleton() -> bool const` (last seen in 4.4)
- `on_bone_pose_update(bone_index: int) -> void` (last seen in 4.2)
- `set_external_skeleton(external_skeleton: NodePath) -> void` (last seen in 4.4)
- `set_use_external_skeleton(use_external_skeleton: bool) -> void` (last seen in 4.4)

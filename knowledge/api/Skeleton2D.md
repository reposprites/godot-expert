# Skeleton2D (Godot 4.8)

Inherits: `Node2D`

The parent of a hierarchy of `Bone2D`s, used to create a 2D skeletal animation.

## Methods

- `execute_modifications(delta: float, execution_mode: int) -> void`: Executes all the modifications on the `SkeletonModificationStack2D`, if the Skeleton2D has one assigned.
- `get_bone(idx: int) -> Bone2D`: Returns a `Bone2D` from the node hierarchy parented by Skeleton2D. The object to return is identified by the parameter `idx`. Bones are indexed by descending the node hierarchy from top to bottom, adding the children of each branch before moving to the next sibling.
- `get_bone_count() -> int const`: Returns the number of `Bone2D` nodes in the node hierarchy parented by Skeleton2D.
- `get_bone_local_pose_override(bone_idx: int) -> Transform2D`: Returns the local pose override transform for `bone_idx`.
- `get_modification_stack() -> SkeletonModificationStack2D const`: Returns the `SkeletonModificationStack2D` attached to this skeleton, if one exists.
- `get_skeleton() -> RID const`: Returns the `RID` of a Skeleton2D instance.
- `set_bone_local_pose_override(bone_idx: int, override_pose: Transform2D, strength: float, persistent: bool) -> void`: Sets the local pose transform, `override_pose`, for the bone at `bone_idx`.
- `set_modification_stack(modification_stack: SkeletonModificationStack2D) -> void`: Sets the `SkeletonModificationStack2D` attached to this skeleton.

## Signals

- `bone_setup_changed()`: Emitted when the `Bone2D` setup attached to this skeletons changes. This is primarily used internally within the skeleton.

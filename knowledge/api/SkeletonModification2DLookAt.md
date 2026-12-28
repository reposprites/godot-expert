# SkeletonModification2DLookAt (Godot 4.8)

Inherits: `SkeletonModification2D`

A modification that rotates a `Bone2D` node to look at a target.

## Properties

- `bone2d_node: NodePath = NodePath("")`: The `Bone2D` node that the modification will operate on.
- `bone_index: int = -1`: The index of the `Bone2D` node that the modification will operate on.
- `target_nodepath: NodePath = NodePath("")`: The NodePath to the node that is the target for the LookAt modification. This node is what the modification will rotate the `Bone2D` to.

## Methods

- `get_additional_rotation() -> float const`: Returns the amount of additional rotation that is applied after the LookAt modification executes.
- `get_constraint_angle_invert() -> bool const`: Returns whether the constraints to this modification are inverted or not.
- `get_constraint_angle_max() -> float const`: Returns the constraint's maximum allowed angle.
- `get_constraint_angle_min() -> float const`: Returns the constraint's minimum allowed angle.
- `get_enable_constraint() -> bool const`: Returns `true` if the LookAt modification is using constraints.
- `set_additional_rotation(rotation: float) -> void`: Sets the amount of additional rotation that is to be applied after executing the modification. This allows for offsetting the results by the inputted rotation amount.
- `set_constraint_angle_invert(invert: bool) -> void`: When `true`, the modification will use an inverted joint constraint.
- `set_constraint_angle_max(angle_max: float) -> void`: Sets the constraint's maximum allowed angle.
- `set_constraint_angle_min(angle_min: float) -> void`: Sets the constraint's minimum allowed angle.
- `set_enable_constraint(enable_constraint: bool) -> void`: Sets whether this modification will use constraints or not. When `true`, constraints will be applied when solving the LookAt modification.

# Bone2D (Godot 4.8)

Inherits: `Node2D`

A joint used with `Skeleton2D` to control and animate other nodes.

## Properties

- `rest: Transform2D = Transform2D(0, 0, 0, 0, 0, 0)`: Rest transform of the bone. You can reset the node's transforms to this value using `apply_rest`.

## Methods

- `apply_rest() -> void`: Resets the bone to the rest pose. This is equivalent to setting `Node2D.transform` to `rest`.
- `get_autocalculate_length_and_angle() -> bool const`: Returns whether this `Bone2D` is going to autocalculate its length and bone angle using its first `Bone2D` child node, if one exists. If there are no `Bone2D` children, then it cannot autocalculate these values and will print a warning.
- `get_bone_angle() -> float const`: Returns the angle of the bone in the `Bone2D`.
- `get_index_in_skeleton() -> int const`: Returns the node's index as part of the entire skeleton. See `Skeleton2D`.
- `get_length() -> float const`: Returns the length of the bone in the `Bone2D` node.
- `get_skeleton_rest() -> Transform2D const`: Returns the node's `rest` `Transform2D` if it doesn't have a parent, or its rest pose relative to its parent.
- `set_autocalculate_length_and_angle(auto_calculate: bool) -> void`: When set to `true`, the `Bone2D` node will attempt to automatically calculate the bone angle and length using the first child `Bone2D` node, if one exists. If none exist, the `Bone2D` cannot automatically calculate these values and will print a warning.
- `set_bone_angle(angle: float) -> void`: Sets the bone angle for the `Bone2D`. This is typically set to the rotation from the `Bone2D` to a child `Bone2D` node.
- `set_length(length: float) -> void`: Sets the length of the bone in the `Bone2D`.

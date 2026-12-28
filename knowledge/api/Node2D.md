# Node2D (Godot 4.8)

Inherits: `CanvasItem`

A 2D game object, inherited by all 2D-related nodes. Has a position, rotation, scale, and skew.

## Properties

- `global_position: Vector2`: Global position. See also `position`.
- `global_rotation: float`: Global rotation in radians. See also `rotation`.
- `global_rotation_degrees: float`: Helper property to access `global_rotation` in degrees instead of radians. See also `rotation_degrees`.
- `global_scale: Vector2`: Global scale. See also `scale`.
- `global_skew: float`: Global skew in radians. See also `skew`.
- `global_transform: Transform2D`: Global `Transform2D`. See also `transform`.
- `position: Vector2 = Vector2(0, 0)`: Position, relative to the node's parent. See also `global_position`.
- `rotation: float = 0.0`: Rotation in radians, relative to the node's parent. See also `global_rotation`.
- `rotation_degrees: float`: Helper property to access `rotation` in degrees instead of radians. See also `global_rotation_degrees`.
- `scale: Vector2 = Vector2(1, 1)`: The node's scale, relative to the node's parent. Unscaled value: `(1, 1)`. See also `global_scale`.
- `skew: float = 0.0`: If set to a non-zero value, slants the node in one direction or another. This can be used for pseudo-3D effects. See also `global_skew`.
- `transform: Transform2D`: The node's `Transform2D`, relative to the node's parent. See also `global_transform`.

## Methods

- `apply_scale(ratio: Vector2) -> void`: Multiplies the current scale by the `ratio` vector.
- `get_angle_to(point: Vector2) -> float const`: Returns the angle between the node and the `point` in radians. See also `look_at`.
- `get_relative_transform_to_parent(parent: Node) -> Transform2D const`: Returns the `Transform2D` relative to this node's parent.
- `global_translate(offset: Vector2) -> void`: Adds the `offset` vector to the node's global position.
- `look_at(point: Vector2) -> void`: Rotates the node so that its local +X axis points towards the `point`, which is expected to use global coordinates. This method is a combination of both `rotate` and `get_angle_to`.
- `move_local_x(delta: float, scaled: bool = false) -> void`: Applies a local translation on the node's X axis with the amount specified in `delta`. If `scaled` is `false`, normalizes the movement to occur independently of the node's `scale`.
- `move_local_y(delta: float, scaled: bool = false) -> void`: Applies a local translation on the node's Y axis with the amount specified in `delta`. If `scaled` is `false`, normalizes the movement to occur independently of the node's `scale`.
- `rotate(radians: float) -> void`: Applies a rotation to the node, in radians, starting from its current rotation. This is equivalent to `rotation += radians`.
- `to_global(local_point: Vector2) -> Vector2 const`: Transforms the provided local position into a position in global coordinate space. The input is expected to be local relative to the `Node2D` it is called on. e.g. Applying this method to the positions of child nodes will correctly transform their positions into the global coordinate space, but applying it to a node's own position will give an incorrect result, as it will incorporate the node's own transformation into its global position.
- `to_local(global_point: Vector2) -> Vector2 const`: Transforms the provided global position into a position in local coordinate space. The output will be local relative to the `Node2D` it is called on. e.g. It is appropriate for determining the positions of child nodes, but it is not appropriate for determining its own position relative to its parent.
- `translate(offset: Vector2) -> void`: Translates the node by the given `offset` in local coordinates. This is equivalent to `position += offset`.

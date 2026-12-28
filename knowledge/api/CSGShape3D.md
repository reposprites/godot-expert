# CSGShape3D (Godot 4.8)

Inherits: `GeometryInstance3D`

The CSG base class.

## Properties

- `autosmooth: bool = false` *(since 4.7)*: Enables automatic smoothing. This overrides any smoothing on the CSG node and instead uses `smoothing_angle` to calculate normals based on the angle between faces.
- `calculate_tangents: bool = true`: Calculate tangents for the CSG shape which allows the use of normal and height maps. This is only applied on the root shape, this setting is ignored on any child. Setting this to `false` can speed up shape generation slightly.
- `collision_layer: int = 1`: The physics layers this area is in.
- `collision_mask: int = 1`: The physics layers this CSG shape scans for collisions. Only effective if `use_collision` is `true`. See `Collision layers and masks` in the documentation for more information.
- `collision_priority: float = 1.0`: The priority used to solve colliding when occurring penetration. Only effective if `use_collision` is `true`. The higher the priority is, the lower the penetration into the object will be. This can for example be used to prevent the player from breaking through the boundaries of a level.
- `operation: int = 0`: The operation that is performed on this shape. This is ignored for the first CSG child node as the operation is between this node and the previous child of this nodes parent.
- `smoothing_angle: float = 50.0` *(since 4.7)*: When autosmooth is enabled, faces with an angle between them greater than this will be smoothed, while faces with a smaller angle will remain sharp.
- `snap: float` **deprecated** The CSG library no longer uses snapping.: This property does nothing.
- `use_collision: bool = false`: Adds a collision shape to the physics engine for our CSG shape. This will always act like a static body. Note that the collision shape is still active even if the CSG shape itself is hidden. See also `collision_mask` and `collision_priority`.

## Methods

- `bake_collision_shape() -> ConcavePolygonShape3D` *(since 4.4)*: Returns a baked physics `ConcavePolygonShape3D` of this node's CSG operation result. Returns an empty shape if the node is not a CSG root node or has no valid geometry.
- `bake_static_mesh() -> ArrayMesh` *(since 4.4)*: Returns a baked static `ArrayMesh` of this node's CSG operation result. Materials from involved CSG nodes are added as extra mesh surfaces. Returns an empty mesh if the node is not a CSG root node or has no valid geometry.
- `get_collision_layer_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `collision_layer` is enabled, given a `layer_number` between 1 and 32.
- `get_collision_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.
- `get_meshes() -> Array const`: Returns an `Array` with two elements, the first is the `Transform3D` of this node and the second is the root `Mesh` of this node. Only works when this node is the root shape.
- `is_root_shape() -> bool const`: Returns `true` if this is a root shape and is thus the object that is rendered.
- `set_collision_layer_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `collision_layer`, given a `layer_number` between 1 and 32.
- `set_collision_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.

## Constants

- `OPERATION_UNION = 0 [Operation]`: Geometry of both primitives is merged, intersecting geometry is removed.
- `OPERATION_INTERSECTION = 1 [Operation]`: Only intersecting geometry remains, the rest is removed.
- `OPERATION_SUBTRACTION = 2 [Operation]`: The second shape is subtracted from the first, leaving a dent with its shape.

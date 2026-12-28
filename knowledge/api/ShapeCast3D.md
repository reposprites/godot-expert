# ShapeCast3D (Godot 4.8)

Inherits: `Node3D`

A 3D shape that sweeps a region of space to detect `CollisionObject3D`s.

## Properties

- `collide_with_areas: bool = false`: If `true`, collisions with `Area3D`s will be reported.
- `collide_with_bodies: bool = true`: If `true`, collisions with `PhysicsBody3D`s will be reported.
- `collision_mask: int = 1`: The shape's collision mask. Only objects in at least one collision layer enabled in the mask will be detected. See `Collision layers and masks` in the documentation for more information.
- `collision_result: Array = []`: Returns the complete collision information from the collision sweep. The data returned is the same as in the `PhysicsDirectSpaceState3D.get_rest_info` method.
- `debug_shape_custom_color: Color = Color(0, 0, 0, 1)`: The custom color to use to draw the shape in the editor and at run-time if `Visible Collision Shapes` is enabled in the `Debug` menu. This color will be highlighted at run-time if the `ShapeCast3D` is colliding with something.
- `enabled: bool = true`: If `true`, collisions will be reported.
- `exclude_parent: bool = true`: If `true`, the parent node will be excluded from collision detection.
- `margin: float = 0.0`: The collision margin for the shape. A larger margin helps detecting collisions more consistently, at the cost of precision.
- `max_results: int = 32`: The number of intersections can be limited with this parameter, to reduce the processing time.
- `shape: Shape3D`: The shape to be used for collision queries.
- `target_position: Vector3 = Vector3(0, -1, 0)`: The shape's destination point, relative to this node's `Node3D.position`.

## Methods

- `add_exception(node: CollisionObject3D) -> void`: Adds a collision exception so the shape does not report collisions with the specified node.
- `add_exception_rid(rid: RID) -> void`: Adds a collision exception so the shape does not report collisions with the specified `RID`.
- `clear_exceptions() -> void`: Removes all collision exceptions for this shape.
- `force_shapecast_update() -> void`: Updates the collision information for the shape immediately, without waiting for the next `_physics_process` call. Use this method, for example, when the shape or its parent has changed state.
- `get_closest_collision_safe_fraction() -> float const`: Returns the fraction from this cast's origin to its `target_position` of how far the shape can move without triggering a collision, as a value between `0.0` and `1.0`.
- `get_closest_collision_unsafe_fraction() -> float const`: Returns the fraction from this cast's origin to its `target_position` of how far the shape must move to trigger a collision, as a value between `0.0` and `1.0`.
- `get_collider(index: int) -> Object const`: Returns the collided `Object` of one of the multiple collisions at `index`, or `null` if no object is intersecting the shape (i.e. `is_colliding` returns `false`).
- `get_collider_rid(index: int) -> RID const`: Returns the `RID` of the collided object of one of the multiple collisions at `index`.
- `get_collider_shape(index: int) -> int const`: Returns the shape ID of the colliding shape of one of the multiple collisions at `index`, or `0` if no object is intersecting the shape (i.e. `is_colliding` returns `false`).
- `get_collision_count() -> int const`: The number of collisions detected at the point of impact. Use this to iterate over multiple collisions as provided by `get_collider`, `get_collider_shape`, `get_collision_point`, and `get_collision_normal` methods.
- `get_collision_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.
- `get_collision_normal(index: int) -> Vector3 const`: Returns the normal of one of the multiple collisions at `index` of the intersecting object.
- `get_collision_point(index: int) -> Vector3 const`: Returns the collision point of one of the multiple collisions at `index` where the shape intersects the colliding object.
- `is_colliding() -> bool const`: Returns whether any object is intersecting with the shape's vector (considering the vector length).
- `remove_exception(node: CollisionObject3D) -> void`: Removes a collision exception so the shape does report collisions with the specified node.
- `remove_exception_rid(rid: RID) -> void`: Removes a collision exception so the shape does report collisions with the specified `RID`.
- `resource_changed(resource: Resource) -> void` **deprecated** Use `Resource.changed` instead.: This method does nothing.
- `set_collision_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.

# RayCast3D (Godot 4.8)

Inherits: `Node3D`

A ray in 3D space, used to find the first collision object it intersects.

## Properties

- `collide_with_areas: bool = false`: If `true`, collisions with `Area3D`s will be reported.
- `collide_with_bodies: bool = true`: If `true`, collisions with `PhysicsBody3D`s will be reported.
- `collision_mask: int = 1`: The ray's collision mask. Only objects in at least one collision layer enabled in the mask will be detected. See `Collision layers and masks` in the documentation for more information.
- `debug_shape_custom_color: Color = Color(0, 0, 0, 1)`: The custom color to use to draw the shape in the editor and at run-time if `Visible Collision Shapes` is enabled in the `Debug` menu. This color will be highlighted at run-time if the `RayCast3D` is colliding with something.
- `debug_shape_thickness: int = 2`: If set to `1`, a line is used as the debug shape. Otherwise, a truncated pyramid is drawn to represent the `RayCast3D`. Requires `Visible Collision Shapes` to be enabled in the `Debug` menu for the debug shape to be visible at run-time.
- `enabled: bool = true`: If `true`, collisions will be reported.
- `exclude_parent: bool = true`: If `true`, this raycast will not report collisions with its parent node. This property only has an effect if the parent node is a `CollisionObject3D`. See also `Node.get_parent` and `add_exception`.
- `hit_back_faces: bool = true` *(since 4.2)*: If `true`, the ray will hit back faces with concave polygon shapes with back face enabled or heightmap shapes.
- `hit_from_inside: bool = false`: If `true`, the ray will detect a hit when starting inside shapes. In this case the collision normal will be `Vector3(0, 0, 0)`. Does not affect shapes with no volume like concave polygon or heightmap.
- `target_position: Vector3 = Vector3(0, -1, 0)`: The ray's destination point, relative to this raycast's `Node3D.position`.

## Methods

- `add_exception(node: CollisionObject3D) -> void`: Adds a collision exception so the ray does not report collisions with the specified `node`.
- `add_exception_rid(rid: RID) -> void`: Adds a collision exception so the ray does not report collisions with the specified `RID`.
- `clear_exceptions() -> void`: Removes all collision exceptions for this ray.
- `force_raycast_update() -> void`: Updates the collision information for the ray immediately, without waiting for the next `_physics_process` call. Use this method, for example, when the ray or its parent has changed state.
- `get_collider() -> Object const`: Returns the first object that the ray intersects, or `null` if no object is intersecting the ray (i.e. `is_colliding` returns `false`).
- `get_collider_rid() -> RID const`: Returns the `RID` of the first object that the ray intersects, or an empty `RID` if no object is intersecting the ray (i.e. `is_colliding` returns `false`).
- `get_collider_shape() -> int const`: Returns the shape ID of the first object that the ray intersects, or `0` if no object is intersecting the ray (i.e. `is_colliding` returns `false`).
- `get_collision_face_index() -> int const` *(since 4.2)*: Returns the collision object's face index at the collision point, or `-1` if the shape intersecting the ray is not a `ConcavePolygonShape3D`.
- `get_collision_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.
- `get_collision_normal() -> Vector3 const`: Returns the normal of the intersecting object's shape at the collision point, or `Vector3(0, 0, 0)` if the ray starts inside the shape and `hit_from_inside` is `true`.
- `get_collision_point() -> Vector3 const`: Returns the collision point at which the ray intersects the closest object, in the global coordinate system. If `hit_from_inside` is `true` and the ray starts inside of a collision shape, this function will return the origin point of the ray.
- `is_colliding() -> bool const`: Returns whether any object is intersecting with the ray's vector (considering the vector length).
- `remove_exception(node: CollisionObject3D) -> void`: Removes a collision exception so the ray can report collisions with the specified `node`.
- `remove_exception_rid(rid: RID) -> void`: Removes a collision exception so the ray can report collisions with the specified `RID`.
- `set_collision_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.

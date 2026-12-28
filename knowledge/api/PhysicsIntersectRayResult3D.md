# PhysicsIntersectRayResult3D (Godot 4.8)

Inherits: `RefCounted`
New in 4.8

Stores the result of a ray intersection query.

## Properties

- `collider: Object`: The colliding object.
- `collider_face_index: int = -1`: The face index at the intersection point.
- `collider_id: int = 0`: The colliding object's ID.
- `collider_rid: RID = RID()`: The intersecting object's `RID`.
- `collider_shape: int = 0`: The shape index of the colliding shape.
- `normal: Vector3 = Vector3(0, 0, 0)`: The object's surface normal at the intersection point, or `Vector3(0, 0, 0)` if the ray starts inside the shape and `PhysicsRayQueryParameters3D.hit_from_inside` is `true`.
- `position: Vector3 = Vector3(0, 0, 0)`: The intersection point.

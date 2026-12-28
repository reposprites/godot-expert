# PhysicsGetRestInfoResult2D (Godot 4.8)

Inherits: `RefCounted`
New in 4.8

Stores the nearest collision information of a shape query.

## Properties

- `collider_id: int = 0`: The colliding object's ID.
- `collider_rid: RID = RID()`: The intersecting object's `RID`.
- `collider_shape: int = 0`: The shape index of the colliding shape.
- `collider_velocity: Vector2 = Vector2(0, 0)`: The colliding object's velocity `Vector2`. If the object is an `Area2D`, the result is `(0, 0)`.
- `normal: Vector2 = Vector2(0, 0)`: The collision normal of the query shape at the intersection point, pointing away from the intersecting object.
- `point: Vector2 = Vector2(0, 0)`: The intersection point.

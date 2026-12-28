# PhysicsPointQueryParameters3D (Godot 4.8)

Inherits: `RefCounted`

Provides parameters for `PhysicsDirectSpaceState3D.intersect_point`.

## Properties

- `collide_with_areas: bool = false`: If `true`, the query will take `Area3D`s into account.
- `collide_with_bodies: bool = true`: If `true`, the query will take `PhysicsBody3D`s into account.
- `collision_mask: int = 4294967295`: The physics layers the query will detect (as a bitmask). By default, all collision layers are detected. See `Collision layers and masks` in the documentation for more information.
- `exclude: RID[] = []`: The list of object `RID`s that will be excluded from collisions. Use `CollisionObject3D.get_rid` to get the `RID` associated with a `CollisionObject3D`-derived node.
- `position: Vector3 = Vector3(0, 0, 0)`: The position being queried for, in global coordinates.

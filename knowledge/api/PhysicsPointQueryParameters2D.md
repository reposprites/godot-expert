# PhysicsPointQueryParameters2D (Godot 4.8)

Inherits: `RefCounted`

Provides parameters for `PhysicsDirectSpaceState2D.intersect_point`.

## Properties

- `canvas_instance_id: int = 0`: If different from `0`, restricts the query to a specific canvas layer specified by its instance ID. See `Object.get_instance_id`.
- `collide_with_areas: bool = false`: If `true`, the query will take `Area2D`s into account.
- `collide_with_bodies: bool = true`: If `true`, the query will take `PhysicsBody2D`s into account.
- `collision_mask: int = 4294967295`: The physics layers the query will detect (as a bitmask). By default, all collision layers are detected. See `Collision layers and masks` in the documentation for more information.
- `exclude: RID[] = []`: The list of object `RID`s that will be excluded from collisions. Use `CollisionObject2D.get_rid` to get the `RID` associated with a `CollisionObject2D`-derived node.
- `position: Vector2 = Vector2(0, 0)`: The position being queried for, in global coordinates.

# PhysicsRayQueryParameters2D (Godot 4.8)

Inherits: `RefCounted`

Provides parameters for `PhysicsDirectSpaceState2D.intersect_ray`.

## Properties

- `collide_with_areas: bool = false`: If `true`, the query will take `Area2D`s into account.
- `collide_with_bodies: bool = true`: If `true`, the query will take `PhysicsBody2D`s into account.
- `collision_mask: int = 4294967295`: The physics layers the query will detect (as a bitmask). By default, all collision layers are detected. See `Collision layers and masks` in the documentation for more information.
- `exclude: RID[] = []`: The list of object `RID`s that will be excluded from collisions. Use `CollisionObject2D.get_rid` to get the `RID` associated with a `CollisionObject2D`-derived node.
- `from: Vector2 = Vector2(0, 0)`: The starting point of the ray being queried for, in global coordinates.
- `hit_from_inside: bool = false`: If `true`, the query will detect a hit when starting inside shapes. In this case the collision normal will be `Vector2(0, 0)`. Does not affect concave polygon shapes.
- `to: Vector2 = Vector2(0, 0)`: The ending point of the ray being queried for, in global coordinates.

## Methods

- `create(from: Vector2, to: Vector2, collision_mask: int = 4294967295, exclude: RID[] = []) -> PhysicsRayQueryParameters2D static`: Returns a new, pre-configured `PhysicsRayQueryParameters2D` object. Use it to quickly create query parameters using the most common options.

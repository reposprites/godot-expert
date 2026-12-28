# PhysicsRayQueryParameters3D (Godot 4.8)

Inherits: `RefCounted`

Provides parameters for `PhysicsDirectSpaceState3D.intersect_ray`.

## Properties

- `collide_with_areas: bool = false`: If `true`, the query will take `Area3D`s into account.
- `collide_with_bodies: bool = true`: If `true`, the query will take `PhysicsBody3D`s into account.
- `collision_mask: int = 4294967295`: The physics layers the query will detect (as a bitmask). By default, all collision layers are detected. See `Collision layers and masks` in the documentation for more information.
- `exclude: RID[] = []`: The list of object `RID`s that will be excluded from collisions. Use `CollisionObject3D.get_rid` to get the `RID` associated with a `CollisionObject3D`-derived node.
- `from: Vector3 = Vector3(0, 0, 0)`: The starting point of the ray being queried for, in global coordinates.
- `hit_back_faces: bool = true`: If `true`, the query will hit back faces with concave polygon shapes with back face enabled or heightmap shapes.
- `hit_from_inside: bool = false`: If `true`, the query will detect a hit when starting inside shapes. In this case the collision normal will be `Vector3(0, 0, 0)`. Does not affect concave polygon shapes or heightmap shapes.
- `to: Vector3 = Vector3(0, 0, 0)`: The ending point of the ray being queried for, in global coordinates.

## Methods

- `create(from: Vector3, to: Vector3, collision_mask: int = 4294967295, exclude: RID[] = []) -> PhysicsRayQueryParameters3D static`: Returns a new, pre-configured `PhysicsRayQueryParameters3D` object. Use it to quickly create query parameters using the most common options.

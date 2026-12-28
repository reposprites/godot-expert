# PhysicsShapeQueryParameters3D (Godot 4.8)

Inherits: `RefCounted`

Provides parameters for `PhysicsDirectSpaceState3D`'s methods.

## Properties

- `collide_with_areas: bool = false`: If `true`, the query will take `Area3D`s into account.
- `collide_with_bodies: bool = true`: If `true`, the query will take `PhysicsBody3D`s into account.
- `collision_mask: int = 4294967295`: The physics layers the query will detect (as a bitmask). By default, all collision layers are detected. See `Collision layers and masks` in the documentation for more information.
- `exclude: RID[] = []`: The list of object `RID`s that will be excluded from collisions. Use `CollisionObject3D.get_rid` to get the `RID` associated with a `CollisionObject3D`-derived node.
- `margin: float = 0.0`: The collision margin for the shape.
- `motion: Vector3 = Vector3(0, 0, 0)`: The motion of the shape being queried for.
- `shape: Resource`: The `Shape3D` that will be used for collision/intersection queries. This stores the actual reference which avoids the shape to be released while being used for queries, so always prefer using this over `shape_rid`.
- `shape_rid: RID = RID()`: The queried shape's `RID` that will be used for collision/intersection queries. Use this over `shape` if you want to optimize for performance using the Servers API:
- `transform: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: The queried shape's transform matrix.

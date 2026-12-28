# CollisionPolygon2D (Godot 4.8)

Inherits: `Node2D`

A node that provides a polygon shape to a `CollisionObject2D` parent.

## Properties

- `build_mode: int = 0`: Collision build mode.
- `disabled: bool = false`: If `true`, no collisions will be detected. This property should be changed with `Object.set_deferred`.
- `one_way_collision: bool = false`: If `true`, only edges that face up, relative to `CollisionPolygon2D`'s rotation, will collide with other objects.
- `one_way_collision_direction: Vector2 = Vector2(0, 1)` *(since 4.7)*: The direction used for one-way collision.
- `one_way_collision_margin: float = 1.0`: The margin used for one-way collision (in pixels). Higher values will make the shape thicker, and work better for colliders that enter the polygon at a high velocity.
- `polygon: PackedVector2Array = PackedVector2Array()`: The polygon's list of vertices. Each point will be connected to the next, and the final point will be connected to the first.

## Constants

- `BUILD_SOLIDS = 0 [BuildMode]`: Collisions will include the polygon and its contained area. In this mode the node has the same effect as several `ConvexPolygonShape2D` nodes, one for each convex shape in the convex decomposition of the polygon (but without the overhead of multiple nodes).
- `BUILD_SEGMENTS = 1 [BuildMode]`: Collisions will only include the polygon edges. In this mode the node has the same effect as a single `ConcavePolygonShape2D` made of segments, with the restriction that each segment (after the first one) starts where the previous one ends, and the last one ends where the first one starts (forming a closed but hollow polygon).

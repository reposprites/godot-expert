# ConvexPolygonShape2D (Godot 4.8)

Inherits: `Shape2D`

A 2D convex polygon shape used for physics collision.

## Properties

- `points: PackedVector2Array = PackedVector2Array()`: The polygon's list of vertices that form a convex hull. Can be in either clockwise or counterclockwise order.

## Methods

- `set_point_cloud(point_cloud: PackedVector2Array) -> void`: Based on the set of points provided, this assigns the `points` property using the convex hull algorithm, removing all unneeded points. See `Geometry2D.convex_hull` for details.

# ConcavePolygonShape2D (Godot 4.8)

Inherits: `Shape2D`

A 2D polyline shape used for physics collision.

## Properties

- `segments: PackedVector2Array = PackedVector2Array()`: The array of points that make up the `ConcavePolygonShape2D`'s line segments. The array (of length divisible by two) is naturally divided into pairs (one pair for each segment); each pair consists of the starting point of a segment and the endpoint of a segment.

# PolygonOccluder3D (Godot 4.8)

Inherits: `Occluder3D`

Flat 2D polygon shape for use with occlusion culling in `OccluderInstance3D`.

## Properties

- `polygon: PackedVector2Array = PackedVector2Array()`: The polygon to use for occlusion culling. The polygon can be convex or concave, but it should have as few points as possible to maximize performance.

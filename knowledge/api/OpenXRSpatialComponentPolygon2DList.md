# OpenXRSpatialComponentPolygon2DList (Godot 4.8)

Inherits: `OpenXRSpatialComponentData`
New in 4.6

Object for storing the queries polygon2d result data.

## Methods

- `get_transform(index: int) -> Transform3D const`: Returns the transform for positioning our polygon for the entity at this `index`.
- `get_vertices(snapshot: RID, index: int) -> PackedVector2Array const`: Returns the polygon vertices for the entity at this `index`.

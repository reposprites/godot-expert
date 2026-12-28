# OpenXRSpatialComponentBounded3DList (Godot 4.8)

Inherits: `OpenXRSpatialComponentData`
New in 4.6

Object for storing the queries bounded3d result data.

## Methods

- `get_center_pose(index: int) -> Transform3D const`: Returns the center of our bounding box for the entity at this `index`.
- `get_size(index: int) -> Vector3 const`: Returns the size of our bounding box for the entity at this `index`.

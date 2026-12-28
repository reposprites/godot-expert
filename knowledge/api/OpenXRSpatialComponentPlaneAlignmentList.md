# OpenXRSpatialComponentPlaneAlignmentList (Godot 4.8)

Inherits: `OpenXRSpatialComponentData`
New in 4.6

Object for storing the queries plane alignment result data.

## Methods

- `get_plane_alignment(index: int) -> int const`: Returns the plane alignment for the parent entity at this `index`.

## Constants

- `PLANE_ALIGNMENT_HORIZONTAL_UPWARD = 0 [PlaneAlignment]`: Plane is facing upward.
- `PLANE_ALIGNMENT_HORIZONTAL_DOWNWARD = 1 [PlaneAlignment]`: Plane is facing downwards.
- `PLANE_ALIGNMENT_VERTICAL = 2 [PlaneAlignment]`: Plane is vertically aligned.
- `PLANE_ALIGNMENT_ARBITRARY = 3 [PlaneAlignment]`: Plane has an arbitrary alignment.

# OpenXRSpatialComponentPlaneSemanticLabelList (Godot 4.8)

Inherits: `OpenXRSpatialComponentData`
New in 4.6

Object for storing the queries plane semantic label result data.

## Methods

- `get_plane_semantic_label(index: int) -> int const`: Returns the plane semantic label for the parent entity at this `index`.

## Constants

- `PLANE_SEMANTIC_LABEL_UNCATEGORIZED = 1 [PlaneSemanticLabel]`: Uncategorized plane.
- `PLANE_SEMANTIC_LABEL_FLOOR = 2 [PlaneSemanticLabel]`: Plane represents a floor.
- `PLANE_SEMANTIC_LABEL_WALL = 3 [PlaneSemanticLabel]`: Plane represents a wall.
- `PLANE_SEMANTIC_LABEL_CEILING = 4 [PlaneSemanticLabel]`: Plane represents a ceiling.
- `PLANE_SEMANTIC_LABEL_TABLE = 5 [PlaneSemanticLabel]`: Plane represents the surface of a table.

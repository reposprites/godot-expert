# XRAnchor3D (Godot 4.8)

Inherits: `XRNode3D`

An anchor point in AR space.

## Methods

- `get_plane() -> Plane const`: Returns a plane aligned with our anchor; handy for intersection testing.
- `get_size() -> Vector3 const`: Returns the estimated size of the plane that was detected. Say when the anchor relates to a table in the real world, this is the estimated size of the surface of that table.

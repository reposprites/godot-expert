# PlaneMesh (Godot 4.8)

Inherits: `PrimitiveMesh`

Class representing a planar `PrimitiveMesh`.

## Properties

- `center_offset: Vector3 = Vector3(0, 0, 0)`: Offset of the generated plane. Useful for particles.
- `orientation: int = 1`: Direction that the `PlaneMesh` is facing.
- `size: Vector2 = Vector2(2, 2)`: Size of the generated plane.
- `subdivide_depth: int = 0`: Number of subdivision along the Z axis.
- `subdivide_width: int = 0`: Number of subdivision along the X axis.

## Constants

- `FACE_X = 0 [Orientation]`: `PlaneMesh` will face the positive X-axis.
- `FACE_Y = 1 [Orientation]`: `PlaneMesh` will face the positive Y-axis. This matches the behavior of the `PlaneMesh` in Godot 3.x.
- `FACE_Z = 2 [Orientation]`: `PlaneMesh` will face the positive Z-axis. This matches the behavior of the QuadMesh in Godot 3.x.

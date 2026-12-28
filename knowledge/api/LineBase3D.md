# LineBase3D (Godot 4.8)

Inherits: `GeometryInstance3D`
New in 4.8

A base class to draw a 3D line in space.

## Constants

- `MESH_ALIGNMENT_LOCAL = 0 [MeshAlignment]`: Align the line normal to the local Y axis of the line node.
- `MESH_ALIGNMENT_BILLBOARD = 1 [MeshAlignment]`: Align the normal of each section of the LineBase3D to face the camera.
- `MESH_ALIGNMENT_MAX = 2 [MeshAlignment]`: Represents the size of the `MeshAlignment` enum.
- `TILING_MODE_STRETCH = 0 [TilingMode]`: Assign UVs from `0` to `1` across the length of the line.
- `TILING_MODE_TILE = 1 [TilingMode]`: Assign UVs from `0` to current length, across the length of the line.
- `TILING_MAX = 2 [TilingMode]`: Represents the size of the `TilingMode` enum.
- `MATERIAL_MODE_MIX = 0 [MaterialMode]`: Assign a built-in mix material to the line.
- `MATERIAL_MODE_ADD = 1 [MaterialMode]`: Assign a built-in additive material to the line.
- `MATERIAL_MODE_CUSTOM = 2 [MaterialMode]`: Assign a custom material to the line.
- `MATERIAL_MODE_MAX = 3 [MaterialMode]`: Represents the size of the `MaterialMode` enum.

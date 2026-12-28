# RDAccelerationStructureGeometry (Godot 4.8)

Inherits: `RefCounted`
New in 4.7

Acceleration structure geometry (used by `RenderingDevice`).

## Properties

- `flags: int = 0`: Flags for the geometry.
- `index_buffer: RID = RID()`: Buffer containing vertex indices. If `null`, triangles are non-indexed.
- `index_count: int = 0`: Number of indices used by this geometry in `index_buffer`.
- `index_offset: int = 0`: Byte offset of the first index in `index_buffer`.
- `vertex_buffer: RID = RID()`: Buffer containing vertices.
- `vertex_count: int = 0`: Number of vertices used by this geometry in `vertex_buffer`.
- `vertex_format: int = 232`: Format of the vertices in `vertex_buffer`.
- `vertex_offset: int = 0`: Byte offset of the first vertex in `vertex_buffer`.
- `vertex_stride: int = 0`: Number of bytes between each vertex in `vertex_buffer`.

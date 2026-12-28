# OpenXRPlaneTracker (Godot 4.8)

Inherits: `OpenXRSpatialEntityTracker`
New in 4.6

Spatial entity tracker for our spatial entity plane tracking extension.

## Properties

- `bounds_size: Vector2 = Vector2(0, 0)`: The bounding size of the plane. This is a 2D size.
- `plane_alignment: int = 0`: The main alignment in space of this plane.
- `plane_label: String = ""`: The semantic label for this plane.

## Methods

- `clear_mesh_data() -> void`: Clears the mesh data for this tracker. You should only call this if you are handling your own discovery logic.
- `get_indices() -> PackedInt32Array const` *(since 4.8)*: Gets the index data for the mesh.
- `get_mesh() -> Mesh`: Gets a mesh created from either the mesh data or from our bounding size for this plane. This mesh is cached and will return the same resource when called while vertex and index data remains unchanged.
- `get_mesh_offset() -> Transform3D const`: Gets the transform by which to offset the mesh and collision shape from our pose to display these correctly.
- `get_shape(thickness: float = 0.01) -> Shape3D`: Gets a collision shape built either from the mesh data or from our bounding size for this plane.
- `get_vertices() -> PackedVector2Array const` *(since 4.8)*: Gets the vertex data for the mesh.
- `set_mesh_data(origin: Transform3D, vertices: PackedVector2Array, indices: PackedInt32Array = PackedInt32Array()) -> void`: Sets the mesh data for this plane. You should only call this if you are handling your own discovery logic.

## Signals

- `mesh_changed()`: Emitted when our mesh data has changed the mesh instance and collision needs to be updated.

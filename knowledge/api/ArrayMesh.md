# ArrayMesh (Godot 4.8)

Inherits: `Mesh`

`Mesh` type that provides utility for constructing a surface from arrays.

## Properties

- `blend_shape_mode: int = 1`: The blend shape mode.
- `custom_aabb: AABB = AABB(0, 0, 0, 0, 0, 0)`: Overrides the `AABB` with one defined by user for use with frustum culling. Especially useful to avoid unexpected culling when using a shader to offset vertices.
- `shadow_mesh: ArrayMesh`: An optional mesh which can be used for rendering shadows and the depth prepass. Can be used to increase performance by supplying a mesh with fused vertices and only vertex position data (without normals, UVs, colors, etc.).

## Methods

- `add_blend_shape(name: StringName) -> void`: Adds name for a blend shape that will be added with `add_surface_from_arrays`. Must be called before surface is added.
- `add_surface_from_arrays(primitive: int, arrays: Array, blend_shapes: Array[] = [], lods: Dictionary = {}, flags: int = 0) -> void`: Creates a new surface. `Mesh.get_surface_count` will become the `surf_idx` for this new surface.
- `clear_blend_shapes() -> void`: Removes all blend shapes from this `ArrayMesh`.
- `clear_surfaces() -> void`: Removes all surfaces from this `ArrayMesh`.
- `get_blend_shape_count() -> int const`: Returns the number of blend shapes that the `ArrayMesh` holds.
- `get_blend_shape_name(index: int) -> StringName const`: Returns the name of the blend shape at this index.
- `lightmap_unwrap(transform: Transform3D, texel_size: float) -> int`: Performs a UV unwrap on the `ArrayMesh` to prepare the mesh for lightmapping.
- `regen_normal_maps() -> void`: Regenerates tangents for each of the `ArrayMesh`'s surfaces.
- `set_blend_shape_name(index: int, name: StringName) -> void`: Sets the name of the blend shape at this index.
- `surface_find_by_name(name: String) -> int const`: Returns the index of the first surface with this name held within this `ArrayMesh`. If none are found, -1 is returned.
- `surface_get_array_index_len(surf_idx: int) -> int const`: Returns the length in indices of the index array in the requested surface (see `add_surface_from_arrays`).
- `surface_get_array_len(surf_idx: int) -> int const`: Returns the length in vertices of the vertex array in the requested surface (see `add_surface_from_arrays`).
- `surface_get_format(surf_idx: int) -> int const`: Returns the format mask of the requested surface (see `add_surface_from_arrays`).
- `surface_get_name(surf_idx: int) -> String const`: Gets the name assigned to this surface.
- `surface_get_primitive_type(surf_idx: int) -> int const`: Returns the primitive type of the requested surface (see `add_surface_from_arrays`).
- `surface_remove(surf_idx: int) -> void` *(since 4.4)*: Removes the surface at the given index from the Mesh, shifting surfaces with higher index down by one.
- `surface_set_name(surf_idx: int, name: String) -> void`: Sets a name for a given surface.
- `surface_update_attribute_region(surf_idx: int, offset: int, data: PackedByteArray) -> void`: Updates the attribute buffer of this mesh's surface with the given `data`. The expected data per attribute is 12 or 8 bytes (4 bytes per float, 2 floats per `Vector2`, and 3 floats per `Vector3`) depending on if the mesh is using `Vector3` or `Vector2` vertices. This value can be determined with `RenderingServer.mesh_surface_get_format_attribute_stride`.
- `surface_update_skin_region(surf_idx: int, offset: int, data: PackedByteArray) -> void`: Updates the skin buffer of this mesh's surface with the given `data`. The expected data per skin is 12 or 8 bytes (4 bytes per float, 2 floats per `Vector2`, and 3 floats per `Vector3`) depending on if the mesh is using `Vector3` or `Vector2` vertices. This value can be determined with `RenderingServer.mesh_surface_get_format_skin_stride`.
- `surface_update_vertex_region(surf_idx: int, offset: int, data: PackedByteArray) -> void`: Updates the vertex buffer of this mesh's surface with the given `data`. The expected data per vertex is 12 or 8 bytes (4 bytes per float, 2 floats per `Vector2`, and 3 floats per `Vector3`) depending on if the mesh is using `Vector3` or `Vector2` vertices. This value can be determined with `RenderingServer.mesh_surface_get_format_vertex_stride`.

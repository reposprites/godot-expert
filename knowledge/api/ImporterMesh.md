# ImporterMesh (Godot 4.8)

Inherits: `Resource`

A `Resource` that contains vertex array-based geometry during the import process.

## Methods

- `add_blend_shape(name: String) -> void`: Adds name for a blend shape that will be added with `add_surface`. Must be called before surface is added.
- `add_surface(primitive: int, arrays: Array, blend_shapes: Array[] = [], lods: Dictionary = {}, material: Material = null, name: String = "", flags: int = 0) -> void`: Creates a new surface. `Mesh.get_surface_count` will become the `surf_idx` for this new surface.
- `clear() -> void`: Removes all surfaces and blend shapes from this `ImporterMesh`.
- `from_mesh(mesh: Mesh) -> ImporterMesh static` *(since 4.6)*: Converts the given `Mesh` into an `ImporterMesh` by copying all its surfaces, blend shapes, materials, and metadata into a new `ImporterMesh` object.
- `generate_lods(normal_merge_angle: float, normal_split_angle: float, bone_transform_array: Array) -> void`: Generates all lods for this ImporterMesh.
- `get_blend_shape_count() -> int const`: Returns the number of blend shapes that the mesh holds.
- `get_blend_shape_mode() -> int const`: Returns the blend shape mode for this Mesh.
- `get_blend_shape_name(blend_shape_idx: int) -> String const`: Returns the name of the blend shape at this index.
- `get_lightmap_size_hint() -> Vector2i const`: Returns the size hint of this mesh for lightmap-unwrapping in UV-space.
- `get_mesh(base_mesh: ArrayMesh = null) -> ArrayMesh`: Returns the mesh data represented by this `ImporterMesh` as a usable `ArrayMesh`.
- `get_surface_arrays(surface_idx: int) -> Array const`: Returns the arrays for the vertices, normals, UVs, etc. that make up the requested surface. See `add_surface`.
- `get_surface_blend_shape_arrays(surface_idx: int, blend_shape_idx: int) -> Array const`: Returns a single set of blend shape arrays for the requested blend shape index for a surface.
- `get_surface_count() -> int const`: Returns the number of surfaces that the mesh holds.
- `get_surface_format(surface_idx: int) -> int const`: Returns the format of the surface that the mesh holds.
- `get_surface_lod_count(surface_idx: int) -> int const`: Returns the number of lods that the mesh holds on a given surface.
- `get_surface_lod_indices(surface_idx: int, lod_idx: int) -> PackedInt32Array const`: Returns the index buffer of a lod for a surface.
- `get_surface_lod_size(surface_idx: int, lod_idx: int) -> float const`: Returns the screen ratio which activates a lod for a surface.
- `get_surface_material(surface_idx: int) -> Material const`: Returns a `Material` in a given surface. Surface is rendered using this material.
- `get_surface_name(surface_idx: int) -> String const`: Gets the name assigned to this surface.
- `get_surface_primitive_type(surface_idx: int) -> int`: Returns the primitive type of the requested surface (see `add_surface`).
- `merge_importer_meshes(importer_meshes: ImporterMesh[], relative_transforms: Transform3D[], deduplicate_surfaces: bool = true) -> ImporterMesh static` *(since 4.7)*: Merges multiple `ImporterMesh`es into a single `ImporterMesh`. Each input mesh is transformed by the corresponding `Transform3D` in the `relative_transforms` array, which must be the same size as `importer_meshes`. Negative scales are supported, and the winding order in the mesh data will be corrected to account for this.
- `set_blend_shape_mode(mode: int) -> void`: Sets the blend shape mode.
- `set_lightmap_size_hint(size: Vector2i) -> void`: Sets the size hint of this mesh for lightmap-unwrapping in UV-space.
- `set_surface_material(surface_idx: int, material: Material) -> void`: Sets a `Material` for a given surface. Surface will be rendered using this material.
- `set_surface_name(surface_idx: int, name: String) -> void`: Sets a name for a given surface.

## Removed (do NOT use, old AI training data may still suggest these)

- `_data: Dictionary = { "surfaces": [] }` (last seen in 4.3)

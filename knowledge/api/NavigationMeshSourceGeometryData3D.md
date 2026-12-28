# NavigationMeshSourceGeometryData3D (Godot 4.8)

Inherits: `Resource`
New in 4.1

Container for parsed source geometry data used in navigation mesh baking.

## Methods

- `add_faces(faces: PackedVector3Array, xform: Transform3D) -> void`: Adds an array of vertex positions to the geometry data for navigation mesh baking to form triangulated faces. For each face the array must have three vertex positions in clockwise winding order. Since `NavigationMesh` resources have no transform, all vertex positions need to be offset by the node's transform using `xform`.
- `add_mesh(mesh: Mesh, xform: Transform3D) -> void`: Adds the geometry data of a `Mesh` resource to the navigation mesh baking data. The mesh must have valid triangulated mesh data to be considered. Since `NavigationMesh` resources have no transform, all vertex positions need to be offset by the node's transform using `xform`.
- `add_mesh_array(mesh_array: Array, xform: Transform3D) -> void`: Adds an `Array` the size of `Mesh.ARRAY_MAX` and with vertices at index `Mesh.ARRAY_VERTEX` and indices at index `Mesh.ARRAY_INDEX` to the navigation mesh baking data. The array must have valid triangulated mesh data to be considered. Since `NavigationMesh` resources have no transform, all vertex positions need to be offset by the node's transform using `xform`.
- `add_projected_obstruction(vertices: PackedVector3Array, elevation: float, height: float, carve: bool) -> void` *(since 4.3)*: Adds a projected obstruction shape to the source geometry. The `vertices` are considered projected on an xz-axes plane, placed at the global y-axis `elevation` and extruded by `height`. If `carve` is `true` the carved shape will not be affected by additional offsets (e.g. agent radius) of the navigation mesh baking process.
- `append_arrays(vertices: PackedFloat32Array, indices: PackedInt32Array) -> void` *(since 4.3)*: Appends arrays of `vertices` and `indices` at the end of the existing arrays. Adds the existing index as an offset to the appended indices.
- `clear() -> void`: Clears the internal data.
- `clear_projected_obstructions() -> void` *(since 4.3)*: Clears all projected obstructions.
- `get_bounds() -> AABB` *(since 4.4)*: Returns an axis-aligned bounding box that covers all the stored geometry data. The bounds are calculated when calling this function with the result cached until further geometry changes are made.
- `get_indices() -> PackedInt32Array const`: Returns the parsed source geometry data indices array.
- `get_projected_obstructions() -> Array const` *(since 4.3)*: Returns the projected obstructions as an `Array` of dictionaries. Each `Dictionary` contains the following entries:
- `get_vertices() -> PackedFloat32Array const`: Returns the parsed source geometry data vertices array.
- `has_data() -> bool`: Returns `true` when parsed source geometry data exists.
- `merge(other_geometry: NavigationMeshSourceGeometryData3D) -> void` *(since 4.3)*: Adds the geometry data of another `NavigationMeshSourceGeometryData3D` to the navigation mesh baking data.
- `set_indices(indices: PackedInt32Array) -> void`: Sets the parsed source geometry data indices. The indices need to be matched with appropriated vertices.
- `set_projected_obstructions(projected_obstructions: Array) -> void` *(since 4.3)*: Sets the projected obstructions with an Array of Dictionaries with the following key value pairs:
- `set_vertices(vertices: PackedFloat32Array) -> void`: Sets the parsed source geometry data vertices. The vertices need to be matched with appropriated indices.

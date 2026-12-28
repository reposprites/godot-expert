# SurfaceTool (Godot 4.8)

Inherits: `RefCounted`

Helper tool to create geometry.

## Methods

- `add_index(index: int) -> void`: Adds a vertex to index array if you are using indexed vertices. Does not need to be called before adding vertices.
- `add_triangle_fan(vertices: PackedVector3Array, uvs: PackedVector2Array = PackedVector2Array(), colors: PackedColorArray = PackedColorArray(), uv2s: PackedVector2Array = PackedVector2Array(), normals: PackedVector3Array = PackedVector3Array(), tangents: Plane[] = []) -> void`: Inserts a triangle fan made of array data into `Mesh` being constructed.
- `add_vertex(vertex: Vector3) -> void`: Specifies the position of current vertex. Should be called after specifying other vertex properties (e.g. Color, UV).
- `append_from(existing: Mesh, surface: int, transform: Transform3D) -> void`: Append vertices from a given `Mesh` surface onto the current vertex array with specified `Transform3D`.
- `begin(primitive: int) -> void`: Called before adding any vertices. Takes the primitive type as an argument (e.g. `Mesh.PRIMITIVE_TRIANGLES`).
- `clear() -> void`: Clear all information passed into the surface tool so far.
- `commit(existing: ArrayMesh = null, flags: int = 0) -> ArrayMesh`: Returns a constructed `ArrayMesh` from current information passed in. If an existing `ArrayMesh` is passed in as an argument, will add an extra surface to the existing `ArrayMesh`.
- `commit_to_arrays() -> Array`: Commits the data to the same format used by `ArrayMesh.add_surface_from_arrays`, `ImporterMesh.add_surface`, and `create_from_arrays`. This way you can further process the mesh data using the `ArrayMesh` or `ImporterMesh` APIs.
- `create_from(existing: Mesh, surface: int) -> void`: Creates a vertex array from an existing `Mesh`.
- `create_from_arrays(arrays: Array, primitive_type: int = 3) -> void` *(since 4.3)*: Creates this SurfaceTool from existing vertex arrays such as returned by `commit_to_arrays`, `Mesh.surface_get_arrays`, `Mesh.surface_get_blend_shape_arrays`, `ImporterMesh.get_surface_arrays`, and `ImporterMesh.get_surface_blend_shape_arrays`. `primitive_type` controls the type of mesh data, defaulting to `Mesh.PRIMITIVE_TRIANGLES`.
- `create_from_blend_shape(existing: Mesh, surface: int, blend_shape: String) -> void`: Creates a vertex array from the specified blend shape of an existing `Mesh`. This can be used to extract a specific pose from a blend shape.
- `deindex() -> void`: Removes the index array by expanding the vertex array.
- `generate_lod(nd_threshold: float, target_index_count: int = 3) -> PackedInt32Array` **deprecated** This method is unused internally, as it does not preserve normals or UVs. Consider using `ImporterMesh.generate_lods` instead.: Generates an LOD for a given `nd_threshold` in linear units (square root of quadric error metric), using at most `target_index_count` indices.
- `generate_normals(flip: bool = false) -> void`: Generates normals from vertices so you do not have to do it manually. If `flip` is `true`, the resulting normals will be inverted. `generate_normals` should be called `after` generating geometry and `before` committing the mesh using `commit` or `commit_to_arrays`. For correct display of normal-mapped surfaces, you will also have to generate tangents using `generate_tangents`.
- `generate_tangents() -> void`: Generates a tangent vector for each vertex. Requires that each vertex already has UVs and normals set (see `generate_normals`).
- `get_aabb() -> AABB const`: Returns the axis-aligned bounding box of the vertex positions.
- `get_custom_format(channel_index: int) -> int const`: Returns the format for custom `channel_index` (currently up to 4). Returns `CUSTOM_MAX` if this custom channel is unused.
- `get_primitive_type() -> int const`: Returns the type of mesh geometry, such as `Mesh.PRIMITIVE_TRIANGLES`.
- `get_skin_weight_count() -> int const`: By default, returns `SKIN_4_WEIGHTS` to indicate only 4 bone influences per vertex are used.
- `index() -> void`: Shrinks the vertex array by creating an index array. This can improve performance by avoiding vertex reuse.
- `optimize_indices_for_cache() -> void`: Optimizes triangle sorting for performance. Requires that `get_primitive_type` is `Mesh.PRIMITIVE_TRIANGLES`.
- `set_bones(bones: PackedInt32Array) -> void`: Specifies an array of bones to use for the `next` vertex. `bones` must contain 4 integers.
- `set_color(color: Color) -> void`: Specifies a `Color` to use for the `next` vertex. If every vertex needs to have this information set and you fail to submit it for the first vertex, this information may not be used at all.
- `set_custom(channel_index: int, custom_color: Color) -> void`: Sets the custom value on this vertex for `channel_index`.
- `set_custom_format(channel_index: int, format: int) -> void`: Sets the color format for this custom `channel_index`. Use `CUSTOM_MAX` to disable.
- `set_material(material: Material) -> void`: Sets `Material` to be used by the `Mesh` you are constructing.
- `set_normal(normal: Vector3) -> void`: Specifies a normal to use for the `next` vertex. If every vertex needs to have this information set and you fail to submit it for the first vertex, this information may not be used at all.
- `set_skin_weight_count(count: int) -> void`: Set to `SKIN_8_WEIGHTS` to indicate that up to 8 bone influences per vertex may be used.
- `set_smooth_group(index: int) -> void`: Specifies the smooth group to use for the `next` vertex. If this is never called, all vertices will have the default smooth group of `0` and will be smoothed with adjacent vertices of the same group. To produce a mesh with flat normals, set the smooth group to `-1`.
- `set_tangent(tangent: Plane) -> void`: Specifies a tangent to use for the `next` vertex. If every vertex needs to have this information set and you fail to submit it for the first vertex, this information may not be used at all.
- `set_uv(uv: Vector2) -> void`: Specifies a set of UV coordinates to use for the `next` vertex. If every vertex needs to have this information set and you fail to submit it for the first vertex, this information may not be used at all.
- `set_uv2(uv2: Vector2) -> void`: Specifies an optional second set of UV coordinates to use for the `next` vertex. If every vertex needs to have this information set and you fail to submit it for the first vertex, this information may not be used at all.
- `set_weights(weights: PackedFloat32Array) -> void`: Specifies weight values to use for the `next` vertex. `weights` must contain 4 values. If every vertex needs to have this information set and you fail to submit it for the first vertex, this information may not be used at all.

## Constants

- `CUSTOM_RGBA8_UNORM = 0 [CustomFormat]`: Limits range of data passed to `set_custom` to unsigned normalized 0 to 1 stored in 8 bits per channel. See `Mesh.ARRAY_CUSTOM_RGBA8_UNORM`.
- `CUSTOM_RGBA8_SNORM = 1 [CustomFormat]`: Limits range of data passed to `set_custom` to signed normalized -1 to 1 stored in 8 bits per channel. See `Mesh.ARRAY_CUSTOM_RGBA8_SNORM`.
- `CUSTOM_RG_HALF = 2 [CustomFormat]`: Stores data passed to `set_custom` as half precision floats, and uses only red and green color channels. See `Mesh.ARRAY_CUSTOM_RG_HALF`.
- `CUSTOM_RGBA_HALF = 3 [CustomFormat]`: Stores data passed to `set_custom` as half precision floats and uses all color channels. See `Mesh.ARRAY_CUSTOM_RGBA_HALF`.
- `CUSTOM_R_FLOAT = 4 [CustomFormat]`: Stores data passed to `set_custom` as full precision floats, and uses only red color channel. See `Mesh.ARRAY_CUSTOM_R_FLOAT`.
- `CUSTOM_RG_FLOAT = 5 [CustomFormat]`: Stores data passed to `set_custom` as full precision floats, and uses only red and green color channels. See `Mesh.ARRAY_CUSTOM_RG_FLOAT`.
- `CUSTOM_RGB_FLOAT = 6 [CustomFormat]`: Stores data passed to `set_custom` as full precision floats, and uses only red, green and blue color channels. See `Mesh.ARRAY_CUSTOM_RGB_FLOAT`.
- `CUSTOM_RGBA_FLOAT = 7 [CustomFormat]`: Stores data passed to `set_custom` as full precision floats, and uses all color channels. See `Mesh.ARRAY_CUSTOM_RGBA_FLOAT`.
- `CUSTOM_MAX = 8 [CustomFormat]`: Used to indicate a disabled custom channel.
- `SKIN_4_WEIGHTS = 0 [SkinWeightCount]`: Each individual vertex can be influenced by only 4 bone weights.
- `SKIN_8_WEIGHTS = 1 [SkinWeightCount]`: Each individual vertex can be influenced by up to 8 bone weights.

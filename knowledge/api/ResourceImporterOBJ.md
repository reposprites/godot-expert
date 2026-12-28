# ResourceImporterOBJ (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports an OBJ 3D model as an independent `Mesh` or scene.

## Properties

- `force_disable_mesh_compression: bool = false`: If `true`, mesh compression will not be used. Consider enabling if you notice blocky artifacts in your mesh normals or UVs, or if you have meshes that are larger than a few thousand meters in each direction.
- `generate_lightmap_uv2: bool = false` *(since 4.4)*: If `true`, generates UV2 on import for `LightmapGI` baking.
- `generate_lightmap_uv2_texel_size: float = 0.2` *(since 4.4)*: Controls the size of each texel on the baked lightmap. A smaller value results in more precise lightmaps, at the cost of larger lightmap sizes and longer bake times.
- `generate_lods: bool = true` *(since 4.4)*: If `true`, generates lower detail variants of the mesh which will be displayed in the distance to improve rendering performance. Not all meshes benefit from LOD, especially if they are never rendered from far away. Disabling this can reduce output file size and speed up importing. See `Mesh level of detail (LOD)` for more information.
- `generate_shadow_mesh: bool = true` *(since 4.4)*: If `true`, enables the generation of shadow meshes on import. This optimizes shadow rendering without reducing quality by welding vertices together when possible. This in turn reduces the memory bandwidth required to render shadows. Shadow mesh generation currently doesn't support using a lower detail level than the source mesh (but shadow rendering will make use of LODs when relevant).
- `generate_tangents: bool = true`: If `true`, generate vertex tangents using `Mikktspace` if the source mesh doesn't have tangent data. When possible, it's recommended to let the 3D modeling software generate tangents on export instead of relying on this option. Tangents are required for correct display of normal and height maps, along with any material/shader features that require tangents.
- `offset_mesh: Vector3 = Vector3(0, 0, 0)`: Offsets the mesh's data by the specified value. This can be used to work around misaligned meshes without having to modify the source file.
- `scale_mesh: Vector3 = Vector3(1, 1, 1)`: Scales the mesh's data by the specified value. This can be used to work around misscaled meshes without having to modify the source file.

## Removed (do NOT use, old AI training data may still suggest these)

- `optimize_mesh: bool = true` (last seen in 4.3)

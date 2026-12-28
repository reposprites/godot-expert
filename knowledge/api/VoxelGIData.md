# VoxelGIData (Godot 4.8)

Inherits: `Resource`

Contains baked voxel global illumination data for use in a `VoxelGI` node.

## Properties

- `bias: float = 1.5`: The normal bias to use for indirect lighting and reflections. Higher values reduce self-reflections visible in non-rough materials, at the cost of more visible light leaking and flatter-looking indirect lighting. To prioritize hiding self-reflections over lighting quality, set `bias` to `0.0` and `normal_bias` to a value between `1.0` and `2.0`.
- `dynamic_range: float = 2.0`: The dynamic range to use (`1.0` represents a low dynamic range scene brightness). Higher values can be used to provide brighter indirect lighting, at the cost of more visible color banding in dark areas (both in indirect lighting and reflections). To avoid color banding, it's recommended to use the lowest value that does not result in visible light clipping.
- `energy: float = 1.0`: The energy of the indirect lighting and reflections produced by the `VoxelGI` node. Higher values result in brighter indirect lighting. If indirect lighting looks too flat, try decreasing `propagation` while increasing `energy` at the same time. See also `use_two_bounces` which influences the indirect lighting's effective brightness.
- `interior: bool = false`: If `true`, `Environment` lighting is ignored by the `VoxelGI` node. If `false`, `Environment` lighting is taken into account by the `VoxelGI` node. `Environment` lighting updates in real-time, which means it can be changed without having to bake the `VoxelGI` node again.
- `normal_bias: float = 0.0`: The normal bias to use for indirect lighting and reflections. Higher values reduce self-reflections visible in non-rough materials, at the cost of more visible light leaking and flatter-looking indirect lighting. See also `bias`. To prioritize hiding self-reflections over lighting quality, set `bias` to `0.0` and `normal_bias` to a value between `1.0` and `2.0`.
- `propagation: float = 0.5`: The multiplier to use when light bounces off a surface. Higher values result in brighter indirect lighting. If indirect lighting looks too flat, try decreasing `propagation` while increasing `energy` at the same time. See also `use_two_bounces` which influences the indirect lighting's effective brightness.
- `use_two_bounces: bool = true`: If `true`, performs two bounces of indirect lighting instead of one. This makes indirect lighting look more natural and brighter at a small performance cost. The second bounce is also visible in reflections. If the scene appears too bright after enabling `use_two_bounces`, adjust `propagation` and `energy`.

## Methods

- `allocate(to_cell_xform: Transform3D, aabb: AABB, octree_size: Vector3, octree_cells: PackedByteArray, data_cells: PackedByteArray, distance_field: PackedByteArray, level_counts: PackedInt32Array) -> void`: Initializes this `VoxelGIData` with the specified data. `octree_cells` must be a multiple of 32. `octree_cells` must be double the size of `data_cells`. The allocated data can be retrieved later using the various getter methods.
- `get_bounds() -> AABB const`: Returns the bounds of the baked voxel data as an `AABB`, which should match `VoxelGI.size` after being baked (which only contains the size as a `Vector3`).
- `get_data_cells() -> PackedByteArray const`: Returns the baked cell data for this `VoxelGIData`.
- `get_level_counts() -> PackedInt32Array const`: Returns the baked level counts for this `VoxelGIData`.
- `get_octree_cells() -> PackedByteArray const`: Returns the baked octree cell data for this `VoxelGIData`.
- `get_octree_size() -> Vector3 const`: Returns the baked octree size for this `VoxelGIData`, which corresponds to the number of subdivisions per axis. This can be viewed in the editor by hovering the `Bake VoxelGI` button at the top of the 3D editor viewport when a `VoxelGI` node is selected and looking at the `Subdivisions` field in the tooltip.
- `get_to_cell_xform() -> Transform3D const`: Returns the baked cell transform for this `VoxelGIData`.

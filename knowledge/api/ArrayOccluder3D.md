# ArrayOccluder3D (Godot 4.8)

Inherits: `Occluder3D`

3D polygon shape for use with occlusion culling in `OccluderInstance3D`.

## Properties

- `indices: PackedInt32Array = PackedInt32Array()`: The occluder's index position. Indices determine which points from the `vertices` array should be drawn, and in which order.
- `vertices: PackedVector3Array = PackedVector3Array()`: The occluder's vertex positions in local 3D coordinates.

## Methods

- `set_arrays(vertices: PackedVector3Array, indices: PackedInt32Array) -> void`: Sets `indices` and `vertices`, while updating the final occluder only once after both values are set.

# OccluderInstance3D (Godot 4.8)

Inherits: `VisualInstance3D`

Provides occlusion culling for 3D nodes, which improves performance in closed areas.

## Properties

- `bake_mask: int = 4294967295`: The visual layers to account for when baking for occluders. Only `MeshInstance3D`s whose `VisualInstance3D.layers` match with this `bake_mask` will be included in the generated occluder mesh. By default, all objects with `opaque` materials are taken into account for the occluder baking.
- `bake_simplification_distance: float = 0.1`: The simplification distance to use for simplifying the generated occluder polygon (in 3D units). Higher values result in a less detailed occluder mesh, which improves performance but reduces culling accuracy.
- `occluder: Occluder3D`: The occluder resource for this `OccluderInstance3D`. You can generate an occluder resource by selecting an `OccluderInstance3D` node then using the `Bake Occluders` button at the top of the editor.

## Methods

- `get_bake_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `bake_mask` is enabled, given a `layer_number` between 1 and 32.
- `set_bake_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `bake_mask`, given a `layer_number` between 1 and 32.

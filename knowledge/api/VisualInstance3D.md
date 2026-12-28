# VisualInstance3D (Godot 4.8)

Inherits: `Node3D`

Parent of all visual 3D nodes.

## Properties

- `layers: int = 1`: The render layer(s) this `VisualInstance3D` is drawn on.
- `sorting_offset: float = 0.0`: The amount by which the depth of this `VisualInstance3D` will be adjusted when sorting by depth. Uses the same units as the engine (which are typically meters). Adjusting it to a higher value will make the `VisualInstance3D` reliably draw on top of other `VisualInstance3D`s that are otherwise positioned at the same spot. To ensure it always draws on top of other objects around it (not positioned at the same spot), set the value to be greater than the distance between this `VisualInstance3D` and the other nearby `VisualInstance3D`s.
- `sorting_use_aabb_center: bool`: If `true`, the object is sorted based on the `AABB` center. The object will be sorted based on the global position otherwise.

## Methods

- `_get_aabb() -> AABB virtual const`
- `get_aabb() -> AABB const`: Returns the `AABB` (also known as the bounding box) for this `VisualInstance3D`.
- `get_base() -> RID const`: Returns the RID of the resource associated with this `VisualInstance3D`. For example, if the Node is a `MeshInstance3D`, this will return the RID of the associated `Mesh`.
- `get_instance() -> RID const`: Returns the RID of this instance. This RID is the same as the RID returned by `RenderingServer.instance_create`. This RID is needed if you want to call `RenderingServer` functions directly on this `VisualInstance3D`.
- `get_layer_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `layers` is enabled, given a `layer_number` between 1 and 20.
- `set_base(base: RID) -> void`: Sets the resource that is instantiated by this `VisualInstance3D`, which changes how the engine handles the `VisualInstance3D` under the hood. Equivalent to `RenderingServer.instance_set_base`.
- `set_layer_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `layers`, given a `layer_number` between 1 and 20.

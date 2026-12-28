# VisualShaderNodeBillboard (Godot 4.8)

Inherits: `VisualShaderNode`

A node that controls how the object faces the camera to be used within the visual shader graph.

## Properties

- `billboard_type: int = 1`: Controls how the object faces the camera.
- `keep_scale: bool = false`: If `true`, the shader will keep the scale set for the mesh. Otherwise, the scale is lost when billboarding.

## Constants

- `BILLBOARD_TYPE_DISABLED = 0 [BillboardType]`: Billboarding is disabled and the node does nothing.
- `BILLBOARD_TYPE_ENABLED = 1 [BillboardType]`: A standard billboarding algorithm is enabled.
- `BILLBOARD_TYPE_FIXED_Y = 2 [BillboardType]`: A billboarding algorithm to rotate around Y-axis is enabled.
- `BILLBOARD_TYPE_PARTICLES = 3 [BillboardType]`: A billboarding algorithm designed to use on particles is enabled.
- `BILLBOARD_TYPE_MAX = 4 [BillboardType]`: Represents the size of the `BillboardType` enum.

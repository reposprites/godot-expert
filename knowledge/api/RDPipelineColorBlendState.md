# RDPipelineColorBlendState (Godot 4.8)

Inherits: `RefCounted`

Pipeline color blend state (used by `RenderingDevice`).

## Properties

- `attachments: RDPipelineColorBlendStateAttachment[] = []`: The attachments that are blended together.
- `blend_constant: Color = Color(0, 0, 0, 1)`: The constant color to blend with. See also `RenderingDevice.draw_list_set_blend_constants`.
- `enable_logic_op: bool = false`: If `true`, performs the logic operation defined in `logic_op`.
- `logic_op: int = 0`: The logic operation to perform for blending. Only effective if `enable_logic_op` is `true`.

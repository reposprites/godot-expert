# RDPipelineSpecializationConstant (Godot 4.8)

Inherits: `RefCounted`

Pipeline specialization constant (used by `RenderingDevice`).

## Properties

- `constant_id: int = 0`: The identifier of the specialization constant. This is a value starting from `0` and that increments for every different specialization constant for a given shader.
- `value: Variant`: The specialization constant's value. Only `, ` and [float] types are valid for specialization constants.

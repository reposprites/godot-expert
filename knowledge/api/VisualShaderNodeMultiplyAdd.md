# VisualShaderNodeMultiplyAdd (Godot 4.8)

Inherits: `VisualShaderNode`

Performs a fused multiply-add operation within the visual shader graph.

## Properties

- `op_type: int = 0`: A type of operands and returned value.

## Constants

- `OP_TYPE_SCALAR = 0 [OpType]`: A floating-point scalar type.
- `OP_TYPE_VECTOR_2D = 1 [OpType]`: A 2D vector type.
- `OP_TYPE_VECTOR_3D = 2 [OpType]`: A 3D vector type.
- `OP_TYPE_VECTOR_4D = 3 [OpType]`: A 4D vector type.
- `OP_TYPE_MAX = 4 [OpType]`: Represents the size of the `OpType` enum.

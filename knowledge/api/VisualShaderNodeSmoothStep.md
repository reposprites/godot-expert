# VisualShaderNodeSmoothStep (Godot 4.8)

Inherits: `VisualShaderNode`

Calculates a SmoothStep function within the visual shader graph.

## Properties

- `op_type: int = 0`: A type of operands and returned value.

## Constants

- `OP_TYPE_SCALAR = 0 [OpType]`: A floating-point scalar type.
- `OP_TYPE_VECTOR_2D = 1 [OpType]`: A 2D vector type.
- `OP_TYPE_VECTOR_2D_SCALAR = 2 [OpType]`: The `x` port uses a 2D vector type. The first two ports use a floating-point scalar type.
- `OP_TYPE_VECTOR_3D = 3 [OpType]`: A 3D vector type.
- `OP_TYPE_VECTOR_3D_SCALAR = 4 [OpType]`: The `x` port uses a 3D vector type. The first two ports use a floating-point scalar type.
- `OP_TYPE_VECTOR_4D = 5 [OpType]`: A 4D vector type.
- `OP_TYPE_VECTOR_4D_SCALAR = 6 [OpType]`: The `a` and `b` ports use a 4D vector type. The `weight` port uses a scalar type.
- `OP_TYPE_MAX = 7 [OpType]`: Represents the size of the `OpType` enum.

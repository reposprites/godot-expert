# VisualShaderNodeRemap (Godot 4.8)

Inherits: `VisualShaderNode`

A visual shader node for remap function.

## Properties

- `op_type: int = 0` *(since 4.4)*

## Constants

- `OP_TYPE_SCALAR = 0 [OpType]` *(since 4.4)*: A floating-point scalar type.
- `OP_TYPE_VECTOR_2D = 1 [OpType]` *(since 4.4)*: A 2D vector type.
- `OP_TYPE_VECTOR_2D_SCALAR = 2 [OpType]` *(since 4.4)*: The `value` port uses a 2D vector type, while the `input min`, `input max`, `output min`, and `output max` ports use a floating-point scalar type.
- `OP_TYPE_VECTOR_3D = 3 [OpType]` *(since 4.4)*: A 3D vector type.
- `OP_TYPE_VECTOR_3D_SCALAR = 4 [OpType]` *(since 4.4)*: The `value` port uses a 3D vector type, while the `input min`, `input max`, `output min`, and `output max` ports use a floating-point scalar type.
- `OP_TYPE_VECTOR_4D = 5 [OpType]` *(since 4.4)*: A 4D vector type.
- `OP_TYPE_VECTOR_4D_SCALAR = 6 [OpType]` *(since 4.4)*: The `value` port uses a 4D vector type, while the `input min`, `input max`, `output min`, and `output max` ports use a floating-point scalar type.
- `OP_TYPE_MAX = 7 [OpType]` *(since 4.4)*: Represents the size of the `OpType` enum.

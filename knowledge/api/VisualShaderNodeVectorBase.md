# VisualShaderNodeVectorBase (Godot 4.8)

Inherits: `VisualShaderNode`

A base type for the nodes that perform vector operations within the visual shader graph.

## Properties

- `op_type: int = 1`: A vector type that this operation is performed on.

## Constants

- `OP_TYPE_VECTOR_2D = 0 [OpType]`: A 2D vector type.
- `OP_TYPE_VECTOR_3D = 1 [OpType]`: A 3D vector type.
- `OP_TYPE_VECTOR_4D = 2 [OpType]`: A 4D vector type.
- `OP_TYPE_MAX = 3 [OpType]`: Represents the size of the `OpType` enum.

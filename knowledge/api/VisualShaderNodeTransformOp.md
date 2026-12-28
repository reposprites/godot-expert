# VisualShaderNodeTransformOp (Godot 4.8)

Inherits: `VisualShaderNode`

A `Transform3D` operator to be used within the visual shader graph.

## Properties

- `operator: int = 0`: The type of the operation to be performed on the transforms.

## Constants

- `OP_AxB = 0 [Operator]`: Multiplies transform `a` by the transform `b`.
- `OP_BxA = 1 [Operator]`: Multiplies transform `b` by the transform `a`.
- `OP_AxB_COMP = 2 [Operator]`: Performs a component-wise multiplication of transform `a` by the transform `b`.
- `OP_BxA_COMP = 3 [Operator]`: Performs a component-wise multiplication of transform `b` by the transform `a`.
- `OP_ADD = 4 [Operator]`: Adds two transforms.
- `OP_A_MINUS_B = 5 [Operator]`: Subtracts the transform `a` from the transform `b`.
- `OP_B_MINUS_A = 6 [Operator]`: Subtracts the transform `b` from the transform `a`.
- `OP_A_DIV_B = 7 [Operator]`: Divides the transform `a` by the transform `b`.
- `OP_B_DIV_A = 8 [Operator]`: Divides the transform `b` by the transform `a`.
- `OP_MAX = 9 [Operator]`: Represents the size of the `Operator` enum.

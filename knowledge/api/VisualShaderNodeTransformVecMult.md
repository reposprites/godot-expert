# VisualShaderNodeTransformVecMult (Godot 4.8)

Inherits: `VisualShaderNode`

Multiplies a `Transform3D` and a `Vector3` within the visual shader graph.

## Properties

- `operator: int = 0`: The multiplication type to be performed.

## Constants

- `OP_AxB = 0 [Operator]`: Multiplies transform `a` by the vector `b`.
- `OP_BxA = 1 [Operator]`: Multiplies vector `b` by the transform `a`.
- `OP_3x3_AxB = 2 [Operator]`: Multiplies transform `a` by the vector `b`, skipping the last row and column of the transform.
- `OP_3x3_BxA = 3 [Operator]`: Multiplies vector `b` by the transform `a`, skipping the last row and column of the transform.
- `OP_MAX = 4 [Operator]`: Represents the size of the `Operator` enum.

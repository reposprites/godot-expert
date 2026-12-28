# VisualShaderNodeVectorOp (Godot 4.8)

Inherits: `VisualShaderNodeVectorBase`

A vector operator to be used within the visual shader graph.

## Properties

- `operator: int = 0`: The operator to be used.

## Constants

- `OP_ADD = 0 [Operator]`: Adds two vectors.
- `OP_SUB = 1 [Operator]`: Subtracts a vector from a vector.
- `OP_MUL = 2 [Operator]`: Multiplies two vectors.
- `OP_DIV = 3 [Operator]`: Divides vector by vector.
- `OP_MOD = 4 [Operator]`: Returns the remainder of the two vectors.
- `OP_POW = 5 [Operator]`: Returns the value of the first parameter raised to the power of the second, for each component of the vectors.
- `OP_MAX = 6 [Operator]`: Returns the greater of two values, for each component of the vectors.
- `OP_MIN = 7 [Operator]`: Returns the lesser of two values, for each component of the vectors.
- `OP_CROSS = 8 [Operator]`: Calculates the cross product of two vectors.
- `OP_ATAN2 = 9 [Operator]`: Returns the arc-tangent of the parameters.
- `OP_REFLECT = 10 [Operator]`: Returns the vector that points in the direction of reflection. `a` is incident vector and `b` is the normal vector.
- `OP_STEP = 11 [Operator]`: Vector step operator. Returns `0.0` if `a` is smaller than `b` and `1.0` otherwise.
- `OP_ENUM_SIZE = 12 [Operator]`: Represents the size of the `Operator` enum.

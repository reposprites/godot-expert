# VisualShaderNodeFloatOp (Godot 4.8)

Inherits: `VisualShaderNode`

A floating-point scalar operator to be used within the visual shader graph.

## Properties

- `operator: int = 0`: An operator to be applied to the inputs.

## Constants

- `OP_ADD = 0 [Operator]`: Sums two numbers using `a + b`.
- `OP_SUB = 1 [Operator]`: Subtracts two numbers using `a - b`.
- `OP_MUL = 2 [Operator]`: Multiplies two numbers using `a * b`.
- `OP_DIV = 3 [Operator]`: Divides two numbers using `a / b`.
- `OP_MOD = 4 [Operator]`: Calculates the remainder of two numbers. Translates to `mod(a, b)` in the Godot Shader Language.
- `OP_POW = 5 [Operator]`: Raises the `a` to the power of `b`. Translates to `pow(a, b)` in the Godot Shader Language.
- `OP_MAX = 6 [Operator]`: Returns the greater of two numbers. Translates to `max(a, b)` in the Godot Shader Language.
- `OP_MIN = 7 [Operator]`: Returns the lesser of two numbers. Translates to `min(a, b)` in the Godot Shader Language.
- `OP_ATAN2 = 8 [Operator]`: Returns the arc-tangent of the parameters. Translates to `atan(a, b)` in the Godot Shader Language.
- `OP_STEP = 9 [Operator]`: Generates a step function by comparing `b`(x) to `a`(edge). Returns 0.0 if `x` is smaller than `edge` and otherwise 1.0. Translates to `step(a, b)` in the Godot Shader Language.
- `OP_ENUM_SIZE = 10 [Operator]`: Represents the size of the `Operator` enum.

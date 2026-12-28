# VisualShaderNodeUIntOp (Godot 4.8)

Inherits: `VisualShaderNode`

An unsigned integer scalar operator to be used within the visual shader graph.

## Properties

- `operator: int = 0`: An operator to be applied to the inputs.

## Constants

- `OP_ADD = 0 [Operator]`: Sums two numbers using `a + b`.
- `OP_SUB = 1 [Operator]`: Subtracts two numbers using `a - b`.
- `OP_MUL = 2 [Operator]`: Multiplies two numbers using `a * b`.
- `OP_DIV = 3 [Operator]`: Divides two numbers using `a / b`.
- `OP_MOD = 4 [Operator]`: Calculates the remainder of two numbers using `a % b`.
- `OP_MAX = 5 [Operator]`: Returns the greater of two numbers. Translates to `max(a, b)` in the Godot Shader Language.
- `OP_MIN = 6 [Operator]`: Returns the lesser of two numbers. Translates to `max(a, b)` in the Godot Shader Language.
- `OP_BITWISE_AND = 7 [Operator]`: Returns the result of bitwise `AND` operation on the integer. Translates to `a & b` in the Godot Shader Language.
- `OP_BITWISE_OR = 8 [Operator]`: Returns the result of bitwise `OR` operation for two integers. Translates to `a | b` in the Godot Shader Language.
- `OP_BITWISE_XOR = 9 [Operator]`: Returns the result of bitwise `XOR` operation for two integers. Translates to `a ^ b` in the Godot Shader Language.
- `OP_BITWISE_LEFT_SHIFT = 10 [Operator]`: Returns the result of bitwise left shift operation on the integer. Translates to `a << b` in the Godot Shader Language.
- `OP_BITWISE_RIGHT_SHIFT = 11 [Operator]`: Returns the result of bitwise right shift operation on the integer. Translates to `a >> b` in the Godot Shader Language.
- `OP_ENUM_SIZE = 12 [Operator]`: Represents the size of the `Operator` enum.

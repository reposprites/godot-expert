# VisualShaderNodeIntFunc (Godot 4.8)

Inherits: `VisualShaderNode`

A scalar integer function to be used within the visual shader graph.

## Properties

- `function: int = 2`: A function to be applied to the scalar.

## Constants

- `FUNC_ABS = 0 [Function]`: Returns the absolute value of the parameter. Translates to `abs(x)` in the Godot Shader Language.
- `FUNC_NEGATE = 1 [Function]`: Negates the `x` using `-(x)`.
- `FUNC_SIGN = 2 [Function]`: Extracts the sign of the parameter. Translates to `sign(x)` in the Godot Shader Language.
- `FUNC_BITWISE_NOT = 3 [Function]`: Returns the result of bitwise `NOT` operation on the integer. Translates to `~a` in the Godot Shader Language.
- `FUNC_MAX = 4 [Function]`: Represents the size of the `Function` enum.

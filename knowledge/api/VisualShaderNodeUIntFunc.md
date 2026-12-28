# VisualShaderNodeUIntFunc (Godot 4.8)

Inherits: `VisualShaderNode`

An unsigned scalar integer function to be used within the visual shader graph.

## Properties

- `function: int = 0`: A function to be applied to the scalar.

## Constants

- `FUNC_NEGATE = 0 [Function]`: Negates the `x` using `-(x)`.
- `FUNC_BITWISE_NOT = 1 [Function]`: Returns the result of bitwise `NOT` operation on the integer. Translates to `~a` in the Godot Shader Language.
- `FUNC_MAX = 2 [Function]`: Represents the size of the `Function` enum.

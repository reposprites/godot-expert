# VisualShaderNodeUVFunc (Godot 4.8)

Inherits: `VisualShaderNode`

Contains functions to modify texture coordinates (`uv`) to be used within the visual shader graph.

## Properties

- `function: int = 0`: A function to be applied to the texture coordinates.

## Constants

- `FUNC_PANNING = 0 [Function]`: Translates `uv` by using `scale` and `offset` values using the following formula: `uv = uv + offset * scale`. `uv` port is connected to `UV` built-in by default.
- `FUNC_SCALING = 1 [Function]`: Scales `uv` by using `scale` and `pivot` values using the following formula: `uv = (uv - pivot) * scale + pivot`. `uv` port is connected to `UV` built-in by default.
- `FUNC_MAX = 2 [Function]`: Represents the size of the `Function` enum.

# VisualShaderNodeColorFunc (Godot 4.8)

Inherits: `VisualShaderNode`

A `Color` function to be used within the visual shader graph.

## Properties

- `function: int = 0`: A function to be applied to the input color.

## Constants

- `FUNC_GRAYSCALE = 0 [Function]`: Converts the color to grayscale using the following formula:
- `FUNC_HSV2RGB = 1 [Function]`: Converts HSV vector to RGB equivalent.
- `FUNC_RGB2HSV = 2 [Function]`: Converts RGB vector to HSV equivalent.
- `FUNC_SEPIA = 3 [Function]`: Applies sepia tone effect using the following formula:
- `FUNC_LINEAR_TO_SRGB = 4 [Function]` *(since 4.4)*: Converts color from linear encoding to nonlinear sRGB encoding using the following formula:
- `FUNC_SRGB_TO_LINEAR = 5 [Function]` *(since 4.4)*: Converts color from nonlinear sRGB encoding to linear encoding using the following formula:
- `FUNC_MAX = 6 [Function]`: Represents the size of the `Function` enum.

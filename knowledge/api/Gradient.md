# Gradient (Godot 4.8)

Inherits: `Resource`

A color transition.

## Properties

- `colors: PackedColorArray = PackedColorArray(0, 0, 0, 1, 1, 1, 1, 1)`: Gradient's colors as a `PackedColorArray`.
- `interpolation_color_space: int = 0` *(since 4.1)*: The color space used to interpolate between points of the gradient. It does not affect the returned colors, which will always use nonlinear sRGB encoding.
- `interpolation_mode: int = 0`: The algorithm used to interpolate between points of the gradient.
- `offsets: PackedFloat32Array = PackedFloat32Array(0, 1)`: Gradient's offsets as a `PackedFloat32Array`.

## Methods

- `add_point(offset: float, color: Color) -> void`: Adds the specified color to the gradient, with the specified offset.
- `get_color(point: int) -> Color`: Returns the color of the gradient color at index `point`.
- `get_offset(point: int) -> float`: Returns the offset of the gradient color at index `point`.
- `get_point_count() -> int const`: Returns the number of colors in the gradient.
- `remove_point(point: int) -> void`: Removes the color at index `point`.
- `reverse() -> void`: Reverses/mirrors the gradient.
- `sample(offset: float) -> Color`: Returns the interpolated color specified by `offset`. `offset` should be between `0.0` and `1.0` (inclusive). Using a value lower than `0.0` will return the same color as `0.0`, and using a value higher than `1.0` will return the same color as `1.0`. If your input value is not within this range, consider using `@GlobalScope.remap` on the input value with output values set to `0.0` and `1.0`.
- `set_color(point: int, color: Color) -> void`: Sets the color of the gradient color at index `point`.
- `set_offset(point: int, offset: float) -> void`: Sets the offset for the gradient color at index `point`.

## Constants

- `GRADIENT_INTERPOLATE_LINEAR = 0 [InterpolationMode]`: Linear interpolation.
- `GRADIENT_INTERPOLATE_CONSTANT = 1 [InterpolationMode]`: Constant interpolation, color changes abruptly at each point and stays uniform between. This might cause visible aliasing when used for a gradient texture in some cases.
- `GRADIENT_INTERPOLATE_CUBIC = 2 [InterpolationMode]`: Cubic interpolation.
- `GRADIENT_COLOR_SPACE_SRGB = 0 [ColorSpace]` *(since 4.1)*: sRGB color space.
- `GRADIENT_COLOR_SPACE_LINEAR_SRGB = 1 [ColorSpace]` *(since 4.1)*: Linear sRGB color space.
- `GRADIENT_COLOR_SPACE_OKLAB = 2 [ColorSpace]` *(since 4.1)*: `Oklab` color space. This color space provides a smooth and uniform-looking transition between colors.

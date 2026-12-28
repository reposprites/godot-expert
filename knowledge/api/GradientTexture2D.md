# GradientTexture2D (Godot 4.8)

Inherits: `Texture2D`

A 2D texture that creates a pattern with colors obtained from a `Gradient`.

## Properties

- `fill: int = 0`: The gradient's fill type.
- `fill_from: Vector2 = Vector2(0, 0)`: The initial offset used to fill the texture specified in UV coordinates.
- `fill_to: Vector2 = Vector2(1, 0)`: The final offset used to fill the texture specified in UV coordinates.
- `gradient: Gradient`: The `Gradient` used to fill the texture.
- `height: int = 64`: The number of vertical color samples that will be obtained from the `Gradient`, which also represents the texture's height.
- `repeat: int = 0`: The gradient's repeat type.
- `resource_local_to_scene: bool = false`
- `use_hdr: bool = false`: If `true`, the generated texture will support high dynamic range (`Image.FORMAT_RGBAF` format). This allows for glow effects to work if `Environment.glow_enabled` is `true`. If `false`, the generated texture will use low dynamic range; overbright colors will be clamped (`Image.FORMAT_RGBA8` format).
- `width: int = 64`: The number of horizontal color samples that will be obtained from the `Gradient`, which also represents the texture's width.

## Constants

- `FILL_LINEAR = 0 [Fill]`: The colors are linearly interpolated in a straight line.
- `FILL_RADIAL = 1 [Fill]`: The colors are linearly interpolated in a circular pattern.
- `FILL_SQUARE = 2 [Fill]` *(since 4.1)*: The colors are linearly interpolated in a square pattern.
- `FILL_CONIC = 3 [Fill]` *(since 4.7)*: The colors are linearly interpolated in a cone pattern.
- `REPEAT_NONE = 0 [Repeat]`: The gradient fill is restricted to the range defined by `fill_from` to `fill_to` offsets.
- `REPEAT = 1 [Repeat]`: The texture is filled starting from `fill_from` to `fill_to` offsets, repeating the same pattern in both directions.
- `REPEAT_MIRROR = 2 [Repeat]`: The texture is filled starting from `fill_from` to `fill_to` offsets, mirroring the pattern in both directions.

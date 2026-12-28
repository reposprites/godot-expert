# GradientTexture1D (Godot 4.8)

Inherits: `Texture2D`

A 1D texture that uses colors obtained from a `Gradient`.

## Properties

- `gradient: Gradient`: The `Gradient` used to fill the texture.
- `resource_local_to_scene: bool = false`
- `use_hdr: bool = false`: If `true`, the generated texture will support high dynamic range (`Image.FORMAT_RGBAF` format). This allows for glow effects to work if `Environment.glow_enabled` is `true`. If `false`, the generated texture will use low dynamic range; overbright colors will be clamped (`Image.FORMAT_RGBA8` format).
- `width: int = 256`: The number of color samples that will be obtained from the `Gradient`.

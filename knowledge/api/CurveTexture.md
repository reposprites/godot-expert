# CurveTexture (Godot 4.8)

Inherits: `Texture2D`

A 1D texture where pixel brightness corresponds to points on a curve.

## Properties

- `curve: Curve`: The `Curve` that is rendered onto the texture. Should be a unit `Curve`.
- `resource_local_to_scene: bool = false`
- `texture_mode: int = 0`: The format the texture should be generated with. When passing a CurveTexture as an input to a `Shader`, this may need to be adjusted.
- `width: int = 256`: The width of the texture (in pixels). Higher values make it possible to represent high-frequency data better (such as sudden direction changes), at the cost of increased generation time and memory usage.

## Constants

- `TEXTURE_MODE_RGB = 0 [TextureMode]`: Store the curve equally across the red, green and blue channels. This uses more video memory, but is more compatible with shaders that only read the green and blue values.
- `TEXTURE_MODE_RED = 1 [TextureMode]`: Store the curve only in the red channel. This saves video memory, but some custom shaders may not be able to work with this.

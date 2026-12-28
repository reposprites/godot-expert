# CurveXYZTexture (Godot 4.8)

Inherits: `Texture2D`

A 1D texture where the red, green, and blue color channels correspond to points on 3 curves.

## Properties

- `curve_x: Curve`: The `Curve` that is rendered onto the texture's red channel. Should be a unit `Curve`.
- `curve_y: Curve`: The `Curve` that is rendered onto the texture's green channel. Should be a unit `Curve`.
- `curve_z: Curve`: The `Curve` that is rendered onto the texture's blue channel. Should be a unit `Curve`.
- `resource_local_to_scene: bool = false`
- `width: int = 256`: The width of the texture (in pixels). Higher values make it possible to represent high-frequency data better (such as sudden direction changes), at the cost of increased generation time and memory usage.

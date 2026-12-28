# PointLight2D (Godot 4.8)

Inherits: `Light2D`

Positional 2D light source.

## Properties

- `height: float = 0.0`: The height of the light. Used with 2D normal mapping. The units are in pixels, e.g. if the height is 100, then it will illuminate an object 100 pixels away at a 45° angle to the plane.
- `offset: Vector2 = Vector2(0, 0)`: The offset of the light's `texture`.
- `texture: Texture2D`: `Texture2D` used for the light's appearance.
- `texture_scale: float = 1.0`: The `texture`'s scale factor.

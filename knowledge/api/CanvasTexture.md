# CanvasTexture (Godot 4.8)

Inherits: `Texture2D`

Texture with optional normal and specular maps for use in 2D rendering.

## Properties

- `diffuse_texture: Texture2D`: The diffuse (color) texture to use. This is the main texture you want to set in most cases.
- `normal_texture: Texture2D`: The normal map texture to use. Only has a visible effect if `Light2D`s are affecting this `CanvasTexture`.
- `resource_local_to_scene: bool = false`
- `specular_color: Color = Color(1, 1, 1, 1)`: The multiplier for specular reflection colors. The `Light2D`'s color is also taken into account when determining the reflection color. Only has a visible effect if `Light2D`s are affecting this `CanvasTexture`.
- `specular_shininess: float = 1.0`: The specular exponent for `Light2D` specular reflections. Higher values result in a more glossy/"wet" look, with reflections becoming more localized and less visible overall. The default value of `1.0` disables specular reflections entirely. Only has a visible effect if `Light2D`s are affecting this `CanvasTexture`.
- `specular_texture: Texture2D`: The specular map to use for `Light2D` specular reflections. This should be a grayscale or colored texture, with brighter areas resulting in a higher `specular_shininess` value. Using a colored `specular_texture` allows controlling specular shininess on a per-channel basis. Only has a visible effect if `Light2D`s are affecting this `CanvasTexture`.
- `texture_filter: int = 0`: The texture filtering mode to use when drawing this `CanvasTexture`.
- `texture_repeat: int = 0`: The texture repeat mode to use when drawing this `CanvasTexture`.

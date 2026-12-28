# AreaLight3D (Godot 4.8)

Inherits: `Light3D`
New in 4.7

An area light, such as a neon light tube or a screen.

## Properties

- `area_attenuation: float = 1.0`: Controls the distance attenuation function for this area light.
- `area_normalize_energy: bool = true`: Defines whether the energy is normalized (divided) by the surface area of the light. If set to `true`, changing the size does not affect the total energy output, and does not dramatically alter the brightness of the scene.
- `area_range: float = 5.0`: The range of the area in meters. This determines the maximum distance from any point on the area at which the area can still emit light.
- `area_size: Vector2 = Vector2(1, 1)`: The extents (width and height) of the area in meters.
- `area_texture: Texture2D`: An optional texture to use as a light source. Changing the texture at runtime might impact performance, as it needs to be drawn to the area light atlas with filtered mipmaps.
- `light_size: float = 0.5`
- `shadow_normal_bias: float = 1.0`

# OmniLight3D (Godot 4.8)

Inherits: `Light3D`

Omnidirectional light, such as a light bulb or a candle.

## Properties

- `light_specular: float = 0.5` *(since 4.4)*
- `omni_attenuation: float = 1.0`: Controls the distance attenuation function for omnilights.
- `omni_range: float = 5.0`: The light's radius. Note that the effectively lit area may appear to be smaller depending on the `omni_attenuation` in use. No matter the `omni_attenuation` in use, the light will never reach anything outside this radius.
- `omni_shadow_mode: int = 1`
- `shadow_normal_bias: float = 1.0`

## Constants

- `SHADOW_DUAL_PARABOLOID = 0 [ShadowMode]`: Shadows are rendered to a dual-paraboloid texture. Faster than `SHADOW_CUBE`, but lower-quality.
- `SHADOW_CUBE = 1 [ShadowMode]`: Shadows are rendered to a cubemap. Slower than `SHADOW_DUAL_PARABOLOID`, but higher-quality.

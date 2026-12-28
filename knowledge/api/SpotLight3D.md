# SpotLight3D (Godot 4.8)

Inherits: `Light3D`

A spotlight, such as a reflector spotlight or a lantern.

## Properties

- `light_specular: float = 0.5` *(since 4.4)*
- `shadow_bias: float = 0.03`
- `shadow_normal_bias: float = 1.0`
- `spot_angle: float = 45.0`: The spotlight's angle in degrees. This is the angular radius, meaning the angle from the -Z axis, the cone's center, to the edge of the cone. The default angular radius of 45 degrees corresponds to a cone with an angular diameter of 90 degrees.
- `spot_angle_attenuation: float = 1.0`: The spotlight's `angular` attenuation curve. See also `spot_attenuation`.
- `spot_attenuation: float = 1.0`: Controls the distance attenuation function for spotlights.
- `spot_range: float = 5.0`: The maximal range that can be reached by the spotlight. Note that the effectively lit area may appear to be smaller depending on the `spot_attenuation` in use. No matter the `spot_attenuation` in use, the light will never reach anything outside this range.

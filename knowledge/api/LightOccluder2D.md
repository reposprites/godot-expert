# LightOccluder2D (Godot 4.8)

Inherits: `Node2D`

Occludes light cast by a Light2D, casting shadows.

## Properties

- `occluder: OccluderPolygon2D`: The `OccluderPolygon2D` used to compute the shadow.
- `occluder_light_mask: int = 1`: The LightOccluder2D's occluder light mask. The LightOccluder2D will cast shadows only from Light2D(s) that have the same light mask(s).
- `sdf_collision: bool = true`: If enabled, the occluder will be part of a real-time generated signed distance field that can be used in custom shaders.

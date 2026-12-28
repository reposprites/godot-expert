# OpenXRCompositionLayerEquirect (Godot 4.8)

Inherits: `OpenXRCompositionLayer`
New in 4.3

An OpenXR composition layer that is rendered as an internal slice of a sphere.

## Properties

- `central_horizontal_angle: float = 1.5707964`: The central horizontal angle of the sphere. Used to set the width.
- `fallback_segments: int = 10`: The number of segments to use in the fallback mesh.
- `lower_vertical_angle: float = 0.7853982`: The lower vertical angle of the sphere. Used (together with `upper_vertical_angle`) to set the height.
- `radius: float = 1.0`: The radius of the sphere.
- `upper_vertical_angle: float = 0.7853982`: The upper vertical angle of the sphere. Used (together with `lower_vertical_angle`) to set the height.

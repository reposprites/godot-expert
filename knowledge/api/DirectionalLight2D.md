# DirectionalLight2D (Godot 4.8)

Inherits: `Light2D`

Directional 2D light from a distance.

## Properties

- `height: float = 0.0`: The height of the light. Used with 2D normal mapping. Ranges from 0 (parallel to the plane) to 1 (perpendicular to the plane).
- `max_distance: float = 10000.0`: The maximum distance from the camera center objects can be before their shadows are culled (in pixels). Decreasing this value can prevent objects located outside the camera from casting shadows (while also improving performance). `Camera2D.zoom` is not taken into account by `max_distance`, which means that at higher zoom values, shadows will appear to fade out sooner when zooming onto a given point.

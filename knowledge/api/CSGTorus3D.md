# CSGTorus3D (Godot 4.8)

Inherits: `CSGPrimitive3D`

A CSG Torus shape.

## Properties

- `inner_radius: float = 0.5`: The inner radius of the torus.
- `material: Material`: The material used to render the torus.
- `outer_radius: float = 1.0`: The outer radius of the torus.
- `ring_sides: int = 6`: The number of edges each ring of the torus is constructed of.
- `sides: int = 8`: The number of slices the torus is constructed of.
- `smooth_faces: bool = true`: If `true` the normals of the torus are set to give a smooth effect making the torus seem rounded. If `false` the torus will have a flat shaded look.

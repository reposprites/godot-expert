# SeparationRayShape3D (Godot 4.8)

Inherits: `Shape3D`

A 3D ray shape used for physics collision that tries to separate itself from any collider.

## Properties

- `length: float = 1.0`: The ray's length.
- `slide_on_slope: bool = false`: If `false` (default), the shape always separates and returns a normal along its own direction.

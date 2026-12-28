# SeparationRayShape2D (Godot 4.8)

Inherits: `Shape2D`

A 2D ray shape used for physics collision that tries to separate itself from any collider.

## Properties

- `length: float = 20.0`: The ray's length.
- `slide_on_slope: bool = false`: If `false` (default), the shape always separates and returns a normal along its own direction.

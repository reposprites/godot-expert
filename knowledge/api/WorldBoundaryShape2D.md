# WorldBoundaryShape2D (Godot 4.8)

Inherits: `Shape2D`

A 2D world boundary (half-plane) shape used for physics collision.

## Properties

- `distance: float = 0.0`: The distance from the origin to the line, expressed in terms of `normal` (according to its direction and magnitude). Actual absolute distance from the origin to the line can be calculated as `abs(distance) / normal.length()`.
- `normal: Vector2 = Vector2(0, -1)`: The line's normal, typically a unit vector. Its direction indicates the non-colliding half-plane. Can be of any length but zero. Defaults to `Vector2.UP`.

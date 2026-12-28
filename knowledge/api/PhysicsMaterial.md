# PhysicsMaterial (Godot 4.8)

Inherits: `Resource`

Holds physics-related properties of a surface, namely its roughness and bounciness.

## Properties

- `absorbent: bool = false`: If `true`, subtracts the bounciness from the colliding object's bounciness instead of adding it.
- `bounce: float = 0.0`: The body's bounciness. Values range from `0` (no bounce) to `1` (full bounciness).
- `friction: float = 1.0`: The body's friction. Values range from `0` (frictionless) to `1` (maximum friction).
- `rough: bool = false`: If `true`, the physics engine will use the friction of the object marked as "rough" when two objects collide. If `false`, the physics engine will use the lowest friction of all colliding objects instead. If `true` for both colliding objects, the physics engine will use the highest friction.

# StaticBody3D (Godot 4.8)

Inherits: `PhysicsBody3D`

A 3D physics body that can't be moved by external forces. When moved manually, it doesn't affect other bodies in its path.

## Properties

- `constant_angular_velocity: Vector3 = Vector3(0, 0, 0)`: The body's constant angular velocity. This does not rotate the body, but affects touching bodies, as if it were rotating.
- `constant_linear_velocity: Vector3 = Vector3(0, 0, 0)`: The body's constant linear velocity. This does not move the body, but affects touching bodies, as if it were moving.
- `physics_material_override: PhysicsMaterial`: The physics material override for the body.

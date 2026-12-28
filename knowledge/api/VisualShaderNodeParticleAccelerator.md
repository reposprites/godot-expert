# VisualShaderNodeParticleAccelerator (Godot 4.8)

Inherits: `VisualShaderNode`

A visual shader node that accelerates particles.

## Properties

- `mode: int = 0`: Defines in what manner the particles will be accelerated.

## Constants

- `MODE_LINEAR = 0 [Mode]`: The particles will be accelerated based on their velocity.
- `MODE_RADIAL = 1 [Mode]`: The particles will be accelerated towards or away from the center.
- `MODE_TANGENTIAL = 2 [Mode]`: The particles will be accelerated tangentially to the radius vector from center to their position.
- `MODE_MAX = 3 [Mode]`: Represents the size of the `Mode` enum.

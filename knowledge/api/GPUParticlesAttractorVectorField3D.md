# GPUParticlesAttractorVectorField3D (Godot 4.8)

Inherits: `GPUParticlesAttractor3D`

A box-shaped attractor with varying directions and strengths defined in it that influences particles from `GPUParticles3D` nodes.

## Properties

- `size: Vector3 = Vector3(2, 2, 2)`: The size of the vector field box in 3D units.
- `texture: Texture3D`: The 3D texture to be used. Values are linearly interpolated between the texture's pixels.

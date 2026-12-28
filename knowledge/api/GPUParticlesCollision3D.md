# GPUParticlesCollision3D (Godot 4.8)

Inherits: `VisualInstance3D`

Abstract base class for 3D particle collision shapes affecting `GPUParticles3D` nodes.

## Properties

- `cull_mask: int = 4294967295`: The particle rendering layers (`VisualInstance3D.layers`) that will be affected by the collision shape. By default, all particles that have `ParticleProcessMaterial.collision_mode` set to `ParticleProcessMaterial.COLLISION_RIGID` or `ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT` will be affected by a collision shape.

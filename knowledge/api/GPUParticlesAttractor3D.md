# GPUParticlesAttractor3D (Godot 4.8)

Inherits: `VisualInstance3D`

Abstract base class for 3D particle attractors.

## Properties

- `attenuation: float = 1.0`: The particle attractor's attenuation. Higher values result in more gradual pushing of particles as they come closer to the attractor's origin. Zero or negative values will cause particles to be pushed very fast as soon as the touch the attractor's edges.
- `cull_mask: int = 4294967295`: The particle rendering layers (`VisualInstance3D.layers`) that will be affected by the attractor. By default, all particles are affected by an attractor.
- `directionality: float = 0.0`: Adjusts how directional the attractor is. At `0.0`, the attractor is not directional at all: it will attract particles towards its center. At `1.0`, the attractor is fully directional: particles will always be pushed towards local -Z (or +Z if `strength` is negative).
- `strength: float = 1.0`: Adjusts the strength of the attractor. If `strength` is negative, particles will be pushed in the opposite direction. Particles will be pushed `away` from the attractor's origin if `directionality` is `0.0`, or towards local +Z if `directionality` is greater than `0.0`.

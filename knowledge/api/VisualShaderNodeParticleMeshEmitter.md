# VisualShaderNodeParticleMeshEmitter (Godot 4.8)

Inherits: `VisualShaderNodeParticleEmitter`

A visual shader node that makes particles emitted in a shape defined by a `Mesh`.

## Properties

- `mesh: Mesh`: The `Mesh` that defines emission shape.
- `surface_index: int = 0`: Index of the surface that emits particles. `use_all_surfaces` must be `false` for this to take effect.
- `use_all_surfaces: bool = true`: If `true`, the particles will emit from all surfaces of the mesh.

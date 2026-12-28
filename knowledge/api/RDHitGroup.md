# RDHitGroup (Godot 4.8)

Inherits: `RefCounted`
New in 4.7

Hit group (used by `RenderingDevice`).

## Properties

- `any_hit_shader: RDPipelineShader`: Any-hit shader for this hit group. Executed for each potential intersection. Can be `null`.
- `closest_hit_shader: RDPipelineShader`: Closest-hit shader for this hit group. Executed for the closest intersection. Can be `null`.
- `intersection_shader: RDPipelineShader`: Intersection shader for this hit group. Required for non-triangle geometry. Must be `null` when using for triangle geometry.

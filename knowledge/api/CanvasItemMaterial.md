# CanvasItemMaterial (Godot 4.8)

Inherits: `Material`

A material for `CanvasItem`s.

## Properties

- `blend_mode: int = 0`: The manner in which a material's rendering is applied to underlying textures.
- `light_mode: int = 0`: The manner in which material reacts to lighting.
- `particles_anim_h_frames: int`: The number of columns in the spritesheet assigned as `Texture2D` for a `GPUParticles2D` or `CPUParticles2D`.
- `particles_anim_loop: bool`: If `true`, the particles animation will loop.
- `particles_anim_v_frames: int`: The number of rows in the spritesheet assigned as `Texture2D` for a `GPUParticles2D` or `CPUParticles2D`.
- `particles_animation: bool = false`: If `true`, enable spritesheet-based animation features when assigned to `GPUParticles2D` and `CPUParticles2D` nodes. The `ParticleProcessMaterial.anim_speed_max` or `CPUParticles2D.anim_speed_max` should also be set to a positive value for the animation to play.

## Constants

- `BLEND_MODE_MIX = 0 [BlendMode]`: Mix blending mode. Colors are assumed to be independent of the alpha (opacity) value.
- `BLEND_MODE_ADD = 1 [BlendMode]`: Additive blending mode.
- `BLEND_MODE_SUB = 2 [BlendMode]`: Subtractive blending mode.
- `BLEND_MODE_MUL = 3 [BlendMode]`: Multiplicative blending mode.
- `BLEND_MODE_PREMULT_ALPHA = 4 [BlendMode]`: Mix blending mode. Colors are assumed to be premultiplied by the alpha (opacity) value.
- `LIGHT_MODE_NORMAL = 0 [LightMode]`: Render the material using both light and non-light sensitive material properties.
- `LIGHT_MODE_UNSHADED = 1 [LightMode]`: Render the material as if there were no light.
- `LIGHT_MODE_LIGHT_ONLY = 2 [LightMode]`: Render the material as if there were only light.

# Defaults Godot itself changes per platform

| Setting | Default | Platform | Default there |
|---|---|---|---|
| `audio/driver/mix_rate` | 44100 | web | 0 |
| `audio/driver/output_latency` | 15 | web | 50 |
| `audio/general/default_playback_type` | 0 | web | 1 |
| `rendering/environment/glow/upscale_mode` | 1 | mobile | 0 |
| `rendering/lights_and_shadows/directional_shadow/size` | 4096 | mobile | 2048 |
| `rendering/lights_and_shadows/directional_shadow/soft_shadow_filter_quality` | 2 | mobile | 0 |
| `rendering/lights_and_shadows/positional_shadow/atlas_size` | 4096 | mobile | 2048 |
| `rendering/lights_and_shadows/positional_shadow/soft_shadow_filter_quality` | 2 | mobile | 0 |
| `rendering/reflections/reflection_atlas/reflection_size` | 256 | mobile | 128 |
| `rendering/reflections/sky_reflections/ggx_samples` | 32 | mobile | 16 |
| `rendering/reflections/sky_reflections/texture_array_reflections` | true | mobile | false |
| `rendering/renderer/rendering_method` | "forward_plus" | mobile | "mobile" |
| `rendering/renderer/rendering_method` | "forward_plus" | web | "gl_compatibility" |
| `rendering/rendering_device/driver` | "vulkan" | ios | "metal" |
| `rendering/rendering_device/driver` | "vulkan" | macos | "metal" |
| `rendering/rendering_device/driver` | "vulkan" | visionos | "metal" |
| `rendering/scaling_3d/mode` | 0 | ios | None |
| `rendering/scaling_3d/mode` | 0 | macos | None |
| `rendering/shading/overrides/force_lambert_over_burley` | false | mobile | true |

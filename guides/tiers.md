# The five quality tiers

These values are **recommended starting points**, not official Godot numbers.
Measure on a real device (`Performance.get_monitor`, the editor's visual
profiler) and adjust. Real phone results, some of which contradict the phone
columns, are in `measurements.md`. Renderer capabilities come from
`../knowledge/docs/tutorials/rendering/renderers.rst`, which wins on any conflict.

| Setting | Old phone | New phone | Entry PC | Mid PC | High-end PC |
|---|---|---|---|---|---|
| Renderer | Compatibility | Mobile | Forward+ (Mobile if the game is simple) | Forward+ | Forward+ |
| FPS target | 30 | 60 | 60 | 60-144 | uncapped / display rate |
| 3D render scale | 0.6-0.7 | 0.75-0.85 | 0.75 + FSR | 1.0 | 1.0 |
| Anti-aliasing | none | MSAA 2x | FXAA/SMAA or FSR | MSAA 2x or TAA | MSAA 4x or TAA |
| Sun shadows | off (blob decals / baked) | 2 splits, 30-50 m | 2 splits, 60 m | 4 splits, 100 m | 4 splits, 200 m |
| Omni/spot shadows | none | 0-1 | 2-4 | 4-8 | 8+ |
| Glow | off | on | on | on | on |
| SSAO | baked AO only | baked AO only | off | on | on |
| SSIL / SSR / SDFGI / volumetric fog | not available | not available | off | selective | on |
| Visible triangles per frame | < 100k | < 300k | < 1M | 1-3M | 5M+ |
| Draw calls | < 100 | < 200 | < 800 | < 2000 | < 4000 |
| Texture size (hero / props) | 512 / 256 | 1024 / 512 | 2048 / 1024 | 2048 / 1024 | 4096 / 2048 |
| GPU particles on screen | < 200 (CPUParticles3D) | < 1k | < 5k | < 20k | 50k+ |

## How to ship all five from one project

1. Keep the default overrides: `rendering/renderer/rendering_method` = `forward_plus`,
   `rendering/renderer/rendering_method.mobile` = `mobile`,
   `rendering/renderer/rendering_method.web` = `gl_compatibility`.
2. The renderer cannot change while the game runs. For phones without Vulkan the
   engine falls back to Compatibility (`rendering/rendering_device/fallback_to_opengl3`).
   Build the look so it still works there: no effect that only one renderer has
   may carry gameplay information.
3. Switch everything else at runtime with `../godot/quality_manager.gd`.
4. Offer the tier as a player option and keep automatic fallback on.

## Always true on phones

- Enable `rendering/textures/vram_compression/import_etc2_astc`.
- Heat and battery come from fill rate: lower render scale and transparency
  overlap before cutting triangles.
- In an iPhone browser, do not warm up every shader at once at startup: the
  page can lose its graphics and stay black (one device, cause likely but not
  proven, see `measurements.md`).
- Cap FPS (`Engine.max_fps`). An uncapped menu drains the battery for nothing.
- `physics/common/physics_interpolation` on, then `physics/common/physics_ticks_per_second`
  can drop to 30 on old phones.

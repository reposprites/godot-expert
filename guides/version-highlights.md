# What changed per version for speed and device tiers

Picked from the official changelogs (`../knowledge/changes/changelogs/`) and the
class reference. This is a selection; search the changelogs for anything else.
"Since" matters: check the project's own version before recommending a feature.

| Version | Relevant for performance and devices |
|---|---|
| 4.2 | FSR 2.2 upscaler (Forward+). |
| 4.3 | `TileMapLayer`, `Parallax2D`, `Compositor`. Fewer passes in the Vulkan mobile renderer. Adjustments and color correction in Compatibility. |
| 4.4 | Metal on macOS and iOS, MetalFX upscaling. 2D batching in the RD renderers. Jolt Physics available. Fewer pipeline compilations on mobile (ubershaders). |
| 4.5 | SMAA 1x. Stencil in materials. Far fewer per-frame allocations in the Mobile renderer. Cheaper `ProceduralSkyMaterial`. |
| 4.6 | Jolt is the default for new projects. Mobile glow rewritten for speed (looks different). Material debanding on Mobile. Faster 2D canvas rendering and SceneTree operations. |
| 4.7 | `AreaLight3D`, `DrawableTexture2D`, `VirtualJoystick` for touch controls, HDR output. New projects default to stretch mode `canvas_items` with aspect `expand`. FSR and MetalFX Temporal fall back to bilinear on Mobile. Mobile and Compatibility pick relevant lights per mesh. |
| 4.8 | `Trail3D`, texture streaming (`StreamedTexture2D`, `TextureStreaming`), ASTC 6x6 and high quality profiles, typed physics query result classes such as `PhysicsIntersectRayResult3D`, `VisualShaderGroup`. Faster `Dictionary` and `Array` operations. |

## Not released yet
`../knowledge/unreleased/` lists what is merged after the current stable version.
Never build on it. It may change or be reverted before release.

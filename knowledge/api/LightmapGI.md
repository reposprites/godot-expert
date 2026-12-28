# LightmapGI (Godot 4.8)

Inherits: `VisualInstance3D`

Computes and stores baked lightmaps for fast global illumination.

## Properties

- `bias: float = 0.0005`: The bias to use when computing shadows. Increasing `bias` can fix shadow acne on the resulting baked lightmap, but can introduce peter-panning (shadows not connecting to their casters). Real-time `Light3D` shadows are not affected by this `bias` property.
- `bounce_indirect_energy: float = 1.0` *(since 4.2)*: The energy multiplier for each bounce. Higher values will make indirect lighting brighter. A value of `1.0` represents physically accurate behavior, but higher values can be used to make indirect lighting propagate more visibly when using a low number of bounces. This can be used to speed up bake times by lowering the number of `bounces` then increasing `bounce_indirect_energy`.
- `bounces: int = 3`: Number of light bounces that are taken into account during baking. Higher values result in brighter, more realistic lighting, at the cost of longer bake times. If set to `0`, only environment lighting, direct light and emissive lighting is baked.
- `camera_attributes: CameraAttributes`: The `CameraAttributes` resource that specifies exposure levels to bake at. Auto-exposure and non exposure properties will be ignored. Exposure settings should be used to reduce the dynamic range present when baking. If exposure is too high, the `LightmapGI` will have banding artifacts or may have over-exposure artifacts.
- `denoiser_range: int = 10` *(since 4.3)*: The distance in pixels from which the denoiser samples. Lower values preserve more details, but may give blotchy results if the lightmap quality is not high enough. Only effective if `use_denoiser` is `true` and `ProjectSettings.rendering/lightmapping/denoising/denoiser` is set to JNLM.
- `denoiser_strength: float = 0.1` *(since 4.2)*: The strength of denoising step applied to the generated lightmaps. Only effective if `use_denoiser` is `true` and `ProjectSettings.rendering/lightmapping/denoising/denoiser` is set to JNLM.
- `directional: bool = false`: If `true`, bakes lightmaps to contain directional information as spherical harmonics. This results in more realistic lighting appearance, especially with normal mapped materials and for lights that have their direct light baked (`Light3D.light_bake_mode` set to `Light3D.BAKE_STATIC` and with `Light3D.editor_only` set to `false`). The directional information is also used to provide rough reflections for static and dynamic objects. This has a small run-time performance cost as the shader has to perform more work to interpret the direction information from the lightmap. Directional lightmaps also take longer to bake and result in larger file sizes.
- `environment_custom_color: Color = Color(1, 1, 1, 1)`: The color to use for environment lighting. Only effective if `environment_mode` is `ENVIRONMENT_MODE_CUSTOM_COLOR`.
- `environment_custom_energy: float = 1.0`: The color multiplier to use for environment lighting. Only effective if `environment_mode` is `ENVIRONMENT_MODE_CUSTOM_COLOR`.
- `environment_custom_sky: Sky`: The sky to use as a source of environment lighting. Only effective if `environment_mode` is `ENVIRONMENT_MODE_CUSTOM_SKY`.
- `environment_mode: int = 1`: The environment mode to use when baking lightmaps.
- `generate_probes_subdiv: int = 2`: The level of subdivision to use when automatically generating `LightmapProbe`s for dynamic object lighting. Higher values result in more accurate indirect lighting on dynamic objects, at the cost of longer bake times and larger file sizes.
- `interior: bool = false`: If `true`, ignore environment lighting when baking lightmaps.
- `light_data: LightmapGIData`: The `LightmapGIData` associated to this `LightmapGI` node. This resource is automatically created after baking, and is not meant to be created manually.
- `max_texture_size: int = 16384`: The maximum texture size for the generated texture atlas. Higher values will result in fewer slices being generated, but may not work on all hardware as a result of hardware limitations on texture sizes. Leave `max_texture_size` at its default value of `16384` if unsure.
- `quality: int = 1`: The quality preset to use when baking lightmaps. This affects bake times, but output file sizes remain mostly identical across quality levels.
- `shadowmask_mode: int = 0` *(since 4.4)*: The shadowmasking policy to use for directional shadows on static objects that are baked with this `LightmapGI` instance.
- `specular_intensity: float = 0.0` *(since 4.8)*: The strength of the lightmap's approximated specular lobe. This helps make lightmapped scenes look closer to real-time lighting, which is particularly noticeable for lights that use the `Light3D.BAKE_STATIC` bake mode. Only effective if `directional` is `true`.
- `supersampling: bool = false` *(since 4.4)*: If `true`, lightmaps are baked with the texel scale multiplied with `supersampling_factor` and downsampled before saving the lightmap (so the effective texel density is identical to having supersampling disabled).
- `supersampling_factor: float = 2.0` *(since 4.4)*: The factor by which the texel density is multiplied for supersampling. For best results, use an integer value. While fractional values are allowed, they can result in increased light leaking and a blurry lightmap.
- `texel_scale: float = 1.0` *(since 4.3)*: Scales the lightmap texel density of all meshes for the current bake. This is a multiplier that builds upon the existing lightmap texel size defined in each imported 3D scene, along with the per-mesh density multiplier (which is designed to be used when the same mesh is used at different scales). Lower values will result in faster bake times.
- `use_denoiser: bool = true`: If `true`, uses a GPU-based denoising algorithm on the generated lightmap. This eliminates most noise within the generated lightmap at the cost of longer bake times. File sizes are generally not impacted significantly by the use of a denoiser, although lossless compression may do a better job at compressing a denoised image.
- `use_texture_for_bounces: bool = true` *(since 4.2)*: If `true`, a texture with the lighting information will be generated to speed up the generation of indirect lighting at the cost of some accuracy. The geometry might exhibit extra light leak artifacts when using low resolution lightmaps or UVs that stretch the lightmap significantly across surfaces. Leave `use_texture_for_bounces` at its default value of `true` if unsure.

## Constants

- `BAKE_QUALITY_LOW = 0 [BakeQuality]`: Low bake quality (fastest bake times). The quality of this preset can be adjusted by changing `ProjectSettings.rendering/lightmapping/bake_quality/low_quality_ray_count` and `ProjectSettings.rendering/lightmapping/bake_quality/low_quality_probe_ray_count`.
- `BAKE_QUALITY_MEDIUM = 1 [BakeQuality]`: Medium bake quality (fast bake times). The quality of this preset can be adjusted by changing `ProjectSettings.rendering/lightmapping/bake_quality/medium_quality_ray_count` and `ProjectSettings.rendering/lightmapping/bake_quality/medium_quality_probe_ray_count`.
- `BAKE_QUALITY_HIGH = 2 [BakeQuality]`: High bake quality (slow bake times). The quality of this preset can be adjusted by changing `ProjectSettings.rendering/lightmapping/bake_quality/high_quality_ray_count` and `ProjectSettings.rendering/lightmapping/bake_quality/high_quality_probe_ray_count`.
- `BAKE_QUALITY_ULTRA = 3 [BakeQuality]`: Highest bake quality (slowest bake times). The quality of this preset can be adjusted by changing `ProjectSettings.rendering/lightmapping/bake_quality/ultra_quality_ray_count` and `ProjectSettings.rendering/lightmapping/bake_quality/ultra_quality_probe_ray_count`.
- `GENERATE_PROBES_DISABLED = 0 [GenerateProbes]`: Don't generate additional lightmap probes for lighting dynamic objects. Probes will still be generated on each corner of the LightmapGI's bounds (8 probes total), so that interpolation works correctly when using additional `LightmapProbe` nodes.
- `GENERATE_PROBES_SUBDIV_4 = 1 [GenerateProbes]`: Lowest level of subdivision (fastest bake times, smallest file sizes).
- `GENERATE_PROBES_SUBDIV_8 = 2 [GenerateProbes]`: Low level of subdivision (fast bake times, small file sizes).
- `GENERATE_PROBES_SUBDIV_16 = 3 [GenerateProbes]`: High level of subdivision (slow bake times, large file sizes).
- `GENERATE_PROBES_SUBDIV_32 = 4 [GenerateProbes]`: Highest level of subdivision (slowest bake times, largest file sizes).
- `BAKE_ERROR_OK = 0 [BakeError]`: Lightmap baking was successful.
- `BAKE_ERROR_NO_SCENE_ROOT = 1 [BakeError]`: Lightmap baking failed because the root node for the edited scene could not be accessed.
- `BAKE_ERROR_FOREIGN_DATA = 2 [BakeError]`: Lightmap baking failed as the lightmap data resource is embedded in a foreign resource.
- `BAKE_ERROR_NO_LIGHTMAPPER = 3 [BakeError]`: Lightmap baking failed as there is no lightmapper available in this Godot build.
- `BAKE_ERROR_NO_SAVE_PATH = 4 [BakeError]`: Lightmap baking failed as the `LightmapGIData` save path isn't configured in the resource.
- `BAKE_ERROR_NO_MESHES = 5 [BakeError]`: Lightmap baking failed as there are no meshes whose `GeometryInstance3D.gi_mode` is `GeometryInstance3D.GI_MODE_STATIC` and with valid UV2 mapping in the current scene. You may need to select 3D scenes in the Import dock and change their global illumination mode accordingly.
- `BAKE_ERROR_MESHES_INVALID = 6 [BakeError]`: Lightmap baking failed as the lightmapper failed to analyze some of the meshes marked as static for baking.
- `BAKE_ERROR_CANT_CREATE_IMAGE = 7 [BakeError]`: Lightmap baking failed as the resulting image couldn't be saved or imported by Godot after it was saved.
- `BAKE_ERROR_USER_ABORTED = 8 [BakeError]`: The user aborted the lightmap baking operation (typically by clicking the `Cancel` button in the progress dialog).
- `BAKE_ERROR_TEXTURE_SIZE_TOO_SMALL = 9 [BakeError]` *(since 4.1)*: Lightmap baking failed as the maximum texture size is too small to fit some of the meshes marked for baking.
- `BAKE_ERROR_LIGHTMAP_TOO_SMALL = 10 [BakeError]` *(since 4.3)*: Lightmap baking failed as the lightmap is too small.
- `BAKE_ERROR_ATLAS_TOO_SMALL = 11 [BakeError]` *(since 4.3)*: Lightmap baking failed as the lightmap was unable to fit into an atlas.
- `BAKE_ERROR_TEXTURE_EXCEEDS_DEVICE_LIMIT = 12 [BakeError]` *(since 4.8)*: Lightmap baking failed as the baking process requires a texture larger than the maximum texture size supported by the rendering device. This can happen when `supersampling` is enabled with a high `supersampling_factor`.
- `ENVIRONMENT_MODE_DISABLED = 0 [EnvironmentMode]`: Ignore environment lighting when baking lightmaps.
- `ENVIRONMENT_MODE_SCENE = 1 [EnvironmentMode]`: Use the scene's environment lighting when baking lightmaps.
- `ENVIRONMENT_MODE_CUSTOM_SKY = 2 [EnvironmentMode]`: Use `environment_custom_sky` as a source of environment lighting when baking lightmaps.
- `ENVIRONMENT_MODE_CUSTOM_COLOR = 3 [EnvironmentMode]`: Use `environment_custom_color` multiplied by `environment_custom_energy` as a constant source of environment lighting when baking lightmaps.

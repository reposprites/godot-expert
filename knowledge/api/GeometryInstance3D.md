# GeometryInstance3D (Godot 4.8)

Inherits: `VisualInstance3D`

Base node for geometry-based visual instances.

## Properties

- `cast_shadow: int = 1`: The mode used to cast shadows from this instance.
- `custom_aabb: AABB = AABB(0, 0, 0, 0, 0, 0)`: Overrides the bounding box of this node with a custom one. This can be used to avoid the expensive `AABB` recalculation that happens when a skeleton is used with a `MeshInstance3D` or to have precise control over the `MeshInstance3D`'s bounding box. To use the default AABB, set value to an `AABB` with all fields set to `0.0`. To avoid frustum culling, set `custom_aabb` to a very large AABB that covers your entire game world such as `AABB(-10000, -10000, -10000, 20000, 20000, 20000)`. To disable all forms of culling (including occlusion and layer culling), call `RenderingServer.instance_set_ignore_culling` on the `GeometryInstance3D`'s `RID`.
- `extra_cull_margin: float = 0.0`: The extra distance added to the GeometryInstance3D's bounding box (`AABB`) to increase its cull box.
- `gi_lightmap_scale: int = 0` **deprecated** Use `gi_lightmap_texel_scale` instead.: The texel density to use for lightmapping in `LightmapGI`.
- `gi_lightmap_texel_scale: float = 1.0` *(since 4.4)*: The texel density to use for lightmapping in `LightmapGI`. Greater scale values provide higher resolution in the lightmap, which can result in sharper shadows for lights that have both direct and indirect light baked. However, greater scale values will also increase the space taken by the mesh in the lightmap texture, which increases the memory, storage, and bake time requirements. When using a single mesh at different scales, consider adjusting this value to keep the lightmap texel density consistent across meshes.
- `gi_mode: int = 1`: The global illumination mode to use for the whole geometry. To avoid inconsistent results, use a mode that matches the purpose of the mesh during gameplay (static/dynamic).
- `ignore_occlusion_culling: bool = false`: If `true`, disables occlusion culling for this instance. Useful for gizmos that must be rendered even when occlusion culling is in use.
- `lod_bias: float = 1.0`: Changes how quickly the mesh transitions to a lower level of detail. A value of 0 will force the mesh to its lowest level of detail, a value of 1 will use the default settings, and larger values will keep the mesh in a higher level of detail at farther distances.
- `material_overlay: Material`: The material overlay for the whole geometry.
- `material_override: Material`: The material override for the whole geometry.
- `transparency: float = 0.0`: The transparency applied to the whole geometry (as a multiplier of the materials' existing transparency). `0.0` is fully opaque, while `1.0` is fully transparent. Values greater than `0.0` (exclusive) will force the geometry's materials to go through the transparent pipeline, which is slower to render and can exhibit rendering issues due to incorrect transparency sorting. However, unlike using a transparent material, setting `transparency` to a value greater than `0.0` (exclusive) will `not` disable shadow rendering.
- `visibility_range_begin: float = 0.0`: Starting distance from which the GeometryInstance3D will be visible, taking `visibility_range_begin_margin` into account as well. The default value of 0 is used to disable the range check.
- `visibility_range_begin_margin: float = 0.0`: Margin for the `visibility_range_begin` threshold. The GeometryInstance3D will only change its visibility state when it goes over or under the `visibility_range_begin` threshold by this amount.
- `visibility_range_end: float = 0.0`: Distance from which the GeometryInstance3D will be hidden, taking `visibility_range_end_margin` into account as well. The default value of 0 is used to disable the range check.
- `visibility_range_end_margin: float = 0.0`: Margin for the `visibility_range_end` threshold. The GeometryInstance3D will only change its visibility state when it goes over or under the `visibility_range_end` threshold by this amount.
- `visibility_range_fade_mode: int = 0`: Controls which instances will be faded when approaching the limits of the visibility range.

## Methods

- `get_instance_shader_parameter(name: StringName) -> Variant const`: Get the value of a shader parameter as set on this instance.
- `set_instance_shader_parameter(name: StringName, value: Variant) -> void`: Set the value of a shader uniform for this instance only (`per-instance uniform`). See also `ShaderMaterial.set_shader_parameter` to assign a uniform on all instances using the same `ShaderMaterial`.

## Constants

- `SHADOW_CASTING_SETTING_OFF = 0 [ShadowCastingSetting]`: Will not cast any shadows. Use this to improve performance for small geometry that is unlikely to cast noticeable shadows (such as debris).
- `SHADOW_CASTING_SETTING_ON = 1 [ShadowCastingSetting]`: Will cast shadows from all visible faces in the GeometryInstance3D.
- `SHADOW_CASTING_SETTING_DOUBLE_SIDED = 2 [ShadowCastingSetting]`: Will cast shadows from all visible faces in the GeometryInstance3D.
- `SHADOW_CASTING_SETTING_SHADOWS_ONLY = 3 [ShadowCastingSetting]`: Will only show the shadows casted from this object.
- `GI_MODE_DISABLED = 0 [GIMode]`: Disabled global illumination mode. Use for dynamic objects that do not contribute to global illumination (such as characters). When using `VoxelGI` and SDFGI, the geometry will `receive` indirect lighting and reflections but the geometry will not be considered in GI baking.
- `GI_MODE_STATIC = 1 [GIMode]`: Baked global illumination mode. Use for static objects that contribute to global illumination (such as level geometry). This GI mode is effective when using `VoxelGI`, SDFGI and `LightmapGI`.
- `GI_MODE_DYNAMIC = 2 [GIMode]`: Dynamic global illumination mode. Use for dynamic objects that contribute to global illumination. This GI mode is only effective when using `VoxelGI`, but it has a higher performance impact than `GI_MODE_STATIC`. When using other GI methods, this will act the same as `GI_MODE_DISABLED`. When using `LightmapGI`, the object will receive indirect lighting using lightmap probes instead of using the baked lightmap texture.
- `LIGHTMAP_SCALE_1X = 0 [LightmapScale]` **deprecated** Use `gi_lightmap_texel_scale` instead.: The standard texel density for lightmapping with `LightmapGI`.
- `LIGHTMAP_SCALE_2X = 1 [LightmapScale]` **deprecated** Use `gi_lightmap_texel_scale` instead.: Multiplies texel density by 2× for lightmapping with `LightmapGI`. To ensure consistency in texel density, use this when scaling a mesh by a factor between 1.5 and 3.0.
- `LIGHTMAP_SCALE_4X = 2 [LightmapScale]` **deprecated** Use `gi_lightmap_texel_scale` instead.: Multiplies texel density by 4× for lightmapping with `LightmapGI`. To ensure consistency in texel density, use this when scaling a mesh by a factor between 3.0 and 6.0.
- `LIGHTMAP_SCALE_8X = 3 [LightmapScale]` **deprecated** Use `gi_lightmap_texel_scale` instead.: Multiplies texel density by 8× for lightmapping with `LightmapGI`. To ensure consistency in texel density, use this when scaling a mesh by a factor greater than 6.0.
- `LIGHTMAP_SCALE_MAX = 4 [LightmapScale]` **deprecated** Use `gi_lightmap_texel_scale` instead.: Represents the size of the `LightmapScale` enum.
- `VISIBILITY_RANGE_FADE_DISABLED = 0 [VisibilityRangeFadeMode]`: Will not fade itself nor its visibility dependencies, hysteresis will be used instead. This is the fastest approach to manual LOD, but it can result in noticeable LOD transitions depending on how the LOD meshes are authored. See `visibility_range_begin` and `Node3D.visibility_parent` for more information.
- `VISIBILITY_RANGE_FADE_SELF = 1 [VisibilityRangeFadeMode]`: Will fade-out itself when reaching the limits of its own visibility range. This is slower than `VISIBILITY_RANGE_FADE_DISABLED`, but it can provide smoother transitions. The fading range is determined by `visibility_range_begin_margin` and `visibility_range_end_margin`.
- `VISIBILITY_RANGE_FADE_DEPENDENCIES = 2 [VisibilityRangeFadeMode]`: Will fade-in its visibility dependencies (see `Node3D.visibility_parent`) when reaching the limits of its own visibility range. This is slower than `VISIBILITY_RANGE_FADE_DISABLED`, but it can provide smoother transitions. The fading range is determined by `visibility_range_begin_margin` and `visibility_range_end_margin`.

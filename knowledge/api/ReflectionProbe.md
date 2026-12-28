# ReflectionProbe (Godot 4.8)

Inherits: `VisualInstance3D`

Captures its surroundings to create fast, accurate reflections from a given point.

## Properties

- `ambient_color: Color = Color(0, 0, 0, 1)`: The custom ambient color to use within the `ReflectionProbe`'s box defined by its `size`. Only effective if `ambient_mode` is `AMBIENT_COLOR`.
- `ambient_color_energy: float = 1.0`: The custom ambient color energy to use within the `ReflectionProbe`'s box defined by its `size`. Only effective if `ambient_mode` is `AMBIENT_COLOR`.
- `ambient_mode: int = 1`: The ambient color to use within the `ReflectionProbe`'s box defined by its `size`. The ambient color will smoothly blend with other `ReflectionProbe`s and the rest of the scene (outside the `ReflectionProbe`'s box defined by its `size`).
- `blend_distance: float = 1.0` *(since 4.4)*: Defines the distance in meters over which a probe blends into the scene.
- `box_projection: bool = false`: If `true`, enables box projection. This makes reflections look more correct in rectangle-shaped rooms by offsetting the reflection center depending on the camera's location.
- `cull_mask: int = 1048575`: Sets the cull mask which determines what objects are drawn by this probe. Every `VisualInstance3D` with a layer included in this cull mask will be rendered by the probe. It is best to only include large objects which are likely to take up a lot of space in the reflection in order to save on rendering cost.
- `enable_shadows: bool = false`: If `true`, computes shadows in the reflection probe. This makes the reflection probe slower to render; you may want to disable this if using the `UPDATE_ALWAYS` `update_mode`.
- `intensity: float = 1.0`: Defines the reflection intensity. Intensity modulates the strength of the reflection.
- `interior: bool = false`: If `true`, reflections will ignore sky contribution.
- `max_distance: float = 0.0`: The maximum distance away from the `ReflectionProbe` an object can be before it is culled. Decrease this to improve performance, especially when using the `UPDATE_ALWAYS` `update_mode`.
- `mesh_lod_threshold: float = 1.0`: The automatic LOD bias to use for meshes rendered within the `ReflectionProbe` (this is analog to `Viewport.mesh_lod_threshold`). Higher values will use less detailed versions of meshes that have LOD variations generated. If set to `0.0`, automatic LOD is disabled. Increase `mesh_lod_threshold` to improve performance at the cost of geometry detail, especially when using the `UPDATE_ALWAYS` `update_mode`.
- `origin_offset: Vector3 = Vector3(0, 0, 0)`: Sets the origin offset to be used when this `ReflectionProbe` is in `box_projection` mode. This can be set to a non-zero value to ensure a reflection fits a rectangle-shaped room, while reducing the number of objects that "get in the way" of the reflection.
- `reflection_mask: int = 1048575` *(since 4.3)*: Sets the reflection mask which determines what objects have reflections applied from this probe. Every `VisualInstance3D` with a layer included in this reflection mask will have reflections applied from this probe. See also `cull_mask`, which can be used to exclude objects from appearing in the reflection while still making them affected by the `ReflectionProbe`.
- `size: Vector3 = Vector3(20, 20, 20)`: The size of the reflection probe. The larger the size, the more space covered by the probe, which will lower the perceived resolution. It is best to keep the size only as large as you need it.
- `update_mode: int = 0`: Sets how frequently the `ReflectionProbe` is updated. Can be `UPDATE_ONCE` or `UPDATE_ALWAYS`.

## Constants

- `UPDATE_ONCE = 0 [UpdateMode]`: Update the probe once on the next frame (recommended for most objects). The corresponding radiance map will be generated over the following six frames. This takes more time to update than `UPDATE_ALWAYS`, but it has a lower performance cost and can result in higher-quality reflections. The ReflectionProbe is updated when its transform changes, but not when nearby geometry changes. You can force a `ReflectionProbe` update by moving the `ReflectionProbe` slightly in any direction.
- `UPDATE_ALWAYS = 1 [UpdateMode]`: Update the probe every frame. This provides better results for fast-moving dynamic objects (such as cars). However, it has a significant performance cost. Due to the cost, it's recommended to only use one ReflectionProbe with `UPDATE_ALWAYS` at most per scene. For all other use cases, use `UPDATE_ONCE`.
- `AMBIENT_DISABLED = 0 [AmbientMode]`: Do not apply any ambient lighting inside the `ReflectionProbe`'s box defined by its `size`.
- `AMBIENT_ENVIRONMENT = 1 [AmbientMode]`: Apply automatically-sourced environment lighting inside the `ReflectionProbe`'s box defined by its `size`.
- `AMBIENT_COLOR = 2 [AmbientMode]`: Apply custom ambient lighting inside the `ReflectionProbe`'s box defined by its `size`. See `ambient_color` and `ambient_color_energy`.

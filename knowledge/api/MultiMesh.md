# MultiMesh (Godot 4.8)

Inherits: `Resource`

Provides high-performance drawing of a mesh multiple times using GPU instancing.

## Properties

- `buffer: PackedFloat32Array = PackedFloat32Array()`
- `color_array: PackedColorArray` **deprecated** Accessing this property is very slow. Use `set_instance_color` and `get_instance_color` instead.: Array containing each `Color` used by all instances of this mesh.
- `custom_aabb: AABB = AABB(0, 0, 0, 0, 0, 0)` *(since 4.3)*: Custom AABB for this MultiMesh resource. Setting this manually prevents costly runtime AABB recalculations.
- `custom_data_array: PackedColorArray` **deprecated** Accessing this property is very slow. Use `set_instance_custom_data` and `get_instance_custom_data` instead.: Array containing each custom data value used by all instances of this mesh, as a `PackedColorArray`.
- `instance_count: int = 0`: Number of instances that will get drawn. This clears and (re)sizes the buffers. Setting data format or flags afterwards will have no effect.
- `mesh: Mesh`: `Mesh` resource to be instanced.
- `physics_interpolation_quality: int = 0` *(since 4.4)*: Choose whether to use an interpolation method that favors speed or quality.
- `transform_2d_array: PackedVector2Array` **deprecated** Accessing this property is very slow. Use `set_instance_transform_2d` and `get_instance_transform_2d` instead.: Array containing each `Transform2D` value used by all instances of this mesh, as a `PackedVector2Array`. Each transform is divided into 3 `Vector2` values corresponding to the transforms' `x`, `y`, and `origin`.
- `transform_array: PackedVector3Array` **deprecated** Accessing this property is very slow. Use `set_instance_transform` and `get_instance_transform` instead.: Array containing each `Transform3D` value used by all instances of this mesh, as a `PackedVector3Array`. Each transform is divided into 4 `Vector3` values corresponding to the transforms' `x`, `y`, `z`, and `origin`.
- `transform_format: int = 0`: Format of transform used to transform mesh, either 2D or 3D.
- `use_colors: bool = false`: If `true`, the `MultiMesh` will use color data (see `set_instance_color`). Can only be set when `instance_count` is `0` or less. This means that you need to call this method before setting the instance count, or temporarily reset it to `0`.
- `use_custom_data: bool = false`: If `true`, the `MultiMesh` will use custom data (see `set_instance_custom_data`). Can only be set when `instance_count` is `0` or less. This means that you need to call this method before setting the instance count, or temporarily reset it to `0`.
- `visible_instance_count: int = -1`: Limits the number of instances drawn, -1 draws all instances. Changing this does not change the sizes of the buffers.

## Methods

- `get_aabb() -> AABB const`: Returns the visibility axis-aligned bounding box in local space.
- `get_instance_color(instance: int) -> Color const`: Gets a specific instance's color multiplier.
- `get_instance_custom_data(instance: int) -> Color const`: Returns the custom data that has been set for a specific instance.
- `get_instance_transform(instance: int) -> Transform3D const`: Returns the `Transform3D` of a specific instance.
- `get_instance_transform_2d(instance: int) -> Transform2D const`: Returns the `Transform2D` of a specific instance.
- `reset_instance_physics_interpolation(instance: int) -> void` *(since 4.4)*: When using `physics interpolation`, this function allows you to prevent interpolation on an instance in the current physics tick.
- `reset_instances_physics_interpolation() -> void` *(since 4.6)*: When using `physics interpolation`, this function allows you to prevent interpolation for all instances in the current physics tick.
- `set_buffer_interpolated(buffer_curr: PackedFloat32Array, buffer_prev: PackedFloat32Array) -> void` *(since 4.4)*: An alternative to setting the `buffer` property, which can be used with `physics interpolation`. This method takes two arrays, and can set the data for the current and previous tick in one go. The renderer will automatically interpolate the data at each frame.
- `set_instance_color(instance: int, color: Color) -> void`: Sets the color of a specific instance by `multiplying` the mesh's existing vertex colors. This allows for different color tinting per instance.
- `set_instance_custom_data(instance: int, custom_data: Color) -> void`: Sets custom data for a specific instance. `custom_data` is a `Color` type only to contain 4 floating-point numbers.
- `set_instance_transform(instance: int, transform: Transform3D) -> void`: Sets the `Transform3D` for a specific instance.
- `set_instance_transform_2d(instance: int, transform: Transform2D) -> void`: Sets the `Transform2D` for a specific instance.

## Constants

- `TRANSFORM_2D = 0 [TransformFormat]`: Use this when using 2D transforms.
- `TRANSFORM_3D = 1 [TransformFormat]`: Use this when using 3D transforms.
- `INTERP_QUALITY_FAST = 0 [PhysicsInterpolationQuality]` *(since 4.4)*: Always interpolate using Basis lerping, which can produce warping artifacts in some situations.
- `INTERP_QUALITY_HIGH = 1 [PhysicsInterpolationQuality]` *(since 4.4)*: Attempt to interpolate using Basis slerping (spherical linear interpolation) where possible, otherwise fall back to lerping.

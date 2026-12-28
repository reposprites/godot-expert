# Camera3D (Godot 4.8)

Inherits: `Node3D`

Camera node, displays from a point of view.

## Properties

- `attributes: CameraAttributes`: The `CameraAttributes` to use for this camera.
- `compositor: Compositor` *(since 4.3)*: The `Compositor` to use for this camera.
- `cull_mask: int = 1048575`: The culling mask that describes which `VisualInstance3D.layers` are rendered by this camera. By default, all 20 user-visible layers are rendered.
- `current: bool = false`: If `true`, the ancestor `Viewport` is currently using this camera.
- `doppler_tracking: int = 0`: If not `DOPPLER_TRACKING_DISABLED`, this camera will simulate the `Doppler effect` for objects changed in particular `_process` methods.
- `environment: Environment`: The `Environment` to use for this camera.
- `far: float = 4000.0`: The distance to the far culling boundary for this camera relative to its local Z axis. Higher values allow the camera to see further away, while decreasing `far` can improve performance if it results in objects being partially or fully culled.
- `fov: float = 75.0`: The camera's field of view (also known as FOV), as an angle in degrees. Only applicable in perspective mode. Since `keep_aspect` locks one axis, this property sets the field of view on the other axis.
- `frustum_offset: Vector2 = Vector2(0, 0)`: The camera's frustum offset. This can be changed from the default to create "tilted frustum" effects such as `Y-shearing`.
- `h_offset: float = 0.0`: The horizontal (X) offset of the camera viewport.
- `keep_aspect: int = 1`: The axis to lock during `fov`/`size` adjustments. Can be either `KEEP_WIDTH` or `KEEP_HEIGHT`.
- `near: float = 0.05`: The distance to the near culling boundary for this camera relative to its local Z axis. Lower values allow the camera to see objects more up close to its origin, at the cost of lower precision across the `entire` range. Values lower than the default can lead to increased Z-fighting.
- `projection: int = 0`: The camera's projection mode. In `PROJECTION_PERSPECTIVE` mode, objects' Z distance from the camera's local space scales their perceived size.
- `size: float = 1.0`: The camera's size in meters measured as the diameter of the width or height, depending on `keep_aspect`. Only applicable in orthogonal and frustum modes.
- `v_offset: float = 0.0`: The vertical (Y) offset of the camera viewport.

## Methods

- `clear_current(enable_next: bool = true) -> void`: If this is the current camera, remove it from being current. If `enable_next` is `true`, request to make the next camera current, if any.
- `get_camera_projection() -> Projection const` *(since 4.1)*: Returns the projection matrix that this camera uses to render to its associated viewport. The camera must be part of the scene tree to function.
- `get_camera_rid() -> RID const`: Returns the camera's RID from the `RenderingServer`.
- `get_camera_transform() -> Transform3D const`: Returns the transform of the camera plus the vertical (`v_offset`) and horizontal (`h_offset`) offsets; and any other adjustments made to the position and orientation of the camera by subclassed cameras such as `XRCamera3D`.
- `get_cull_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `cull_mask` is enabled, given a `layer_number` between 1 and 20.
- `get_frustum() -> Plane[] const`: Returns the camera's frustum planes in world space units as an array of `Plane`s in the following order: near, far, left, top, right, bottom. Not to be confused with `frustum_offset`.
- `get_pyramid_shape_rid() -> RID`: Returns the RID of a pyramid shape encompassing the camera's view frustum, ignoring the camera's near plane. The tip of the pyramid represents the position of the camera.
- `is_position_behind(world_point: Vector3) -> bool const`: Returns `true` if the given position is behind the camera (the blue part of the linked diagram). `See this diagram` for an overview of position query methods.
- `is_position_in_frustum(world_point: Vector3) -> bool const`: Returns `true` if the given position is inside the camera's frustum (the green part of the linked diagram). `See this diagram` for an overview of position query methods.
- `make_current() -> void`: Makes this camera the current camera for the `Viewport` (see class description). If the camera node is outside the scene tree, it will attempt to become current once it's added.
- `project_local_ray_normal(screen_point: Vector2) -> Vector3 const`: Returns a normal vector from the screen point location directed along the camera. Orthogonal cameras are normalized. Perspective cameras account for perspective, screen width/height, etc.
- `project_position(screen_point: Vector2, z_depth: float) -> Vector3 const`: Returns the 3D point in world space that maps to the given 2D coordinate in the `Viewport` rectangle on a plane that is the given `z_depth` distance into the scene away from the camera.
- `project_ray_normal(screen_point: Vector2) -> Vector3 const`: Returns a normal vector in world space, that is the result of projecting a point on the `Viewport` rectangle by the inverse camera projection. This is useful for casting rays in the form of (origin, normal) for object intersection or picking.
- `project_ray_origin(screen_point: Vector2) -> Vector3 const`: Returns a 3D position in world space, that is the result of projecting a point on the `Viewport` rectangle by the inverse camera projection. This is useful for casting rays in the form of (origin, normal) for object intersection or picking.
- `set_cull_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `cull_mask`, given a `layer_number` between 1 and 20.
- `set_frustum(size: float, offset: Vector2, z_near: float, z_far: float) -> void`: Sets the camera projection to frustum mode (see `PROJECTION_FRUSTUM`), by specifying a `size`, an `offset`, and the `z_near` and `z_far` clip planes in world space units. The `size` parameter represents the size of the near plane, either its width or height depending on the value of `keep_aspect`. See also `frustum_offset`.
- `set_orthogonal(size: float, z_near: float, z_far: float) -> void`: Sets the camera projection to orthogonal mode (see `PROJECTION_ORTHOGONAL`), by specifying a `size`, and the `z_near` and `z_far` clip planes in world space units.
- `set_perspective(fov: float, z_near: float, z_far: float) -> void`: Sets the camera projection to perspective mode (see `PROJECTION_PERSPECTIVE`), by specifying a `fov` (field of view) angle in degrees, and the `z_near` and `z_far` clip planes in world space units.
- `unproject_position(world_point: Vector3) -> Vector2 const`: Returns the 2D coordinate in the `Viewport` rectangle that maps to the given 3D point in world space.

## Constants

- `PROJECTION_PERSPECTIVE = 0 [ProjectionType]`: Perspective projection. Objects on the screen becomes smaller when they are far away.
- `PROJECTION_ORTHOGONAL = 1 [ProjectionType]`: Orthogonal projection, also known as orthographic projection. Objects remain the same size on the screen no matter how far away they are.
- `PROJECTION_FRUSTUM = 2 [ProjectionType]`: Frustum projection. This mode allows adjusting `frustum_offset` to create "tilted frustum" effects.
- `KEEP_WIDTH = 0 [KeepAspect]`: Preserves the horizontal aspect ratio; also known as Vert- scaling. This is usually the best option for projects running in portrait mode, as taller aspect ratios will benefit from a wider vertical FOV.
- `KEEP_HEIGHT = 1 [KeepAspect]`: Preserves the vertical aspect ratio; also known as Hor+ scaling. This is usually the best option for projects running in landscape mode, as wider aspect ratios will automatically benefit from a wider horizontal FOV.
- `DOPPLER_TRACKING_DISABLED = 0 [DopplerTracking]`: Disables `Doppler effect` simulation (default).
- `DOPPLER_TRACKING_IDLE_STEP = 1 [DopplerTracking]`: Simulate `Doppler effect` by tracking positions of objects that are changed in `_process`. Changes in the relative velocity of this camera compared to those objects affect how audio is perceived (changing the audio's `AudioStreamPlayer3D.pitch_scale`).
- `DOPPLER_TRACKING_PHYSICS_STEP = 2 [DopplerTracking]`: Simulate `Doppler effect` by tracking positions of objects that are changed in `_physics_process`. Changes in the relative velocity of this camera compared to those objects affect how audio is perceived (changing the audio's `AudioStreamPlayer3D.pitch_scale`).

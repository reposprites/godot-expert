# XRInterfaceExtension (Godot 4.8)

Inherits: `XRInterface`

Base class for XR interface extensions (plugins).

## Methods

- `_end_frame() -> void virtual`: Called if interface is active and queues have been submitted.
- `_get_anchor_detection_is_enabled() -> bool virtual const`: Return `true` if anchor detection is enabled for this interface.
- `_get_camera_feed_id() -> int virtual const`: Returns the camera feed ID for the `CameraFeed` registered with the `CameraServer` that should be presented as the background on an AR capable device (if applicable).
- `_get_camera_offsets(tracker_name: StringName) -> Transform3D[] virtual` *(since 4.8)*: Gets an array of offset transforms for each view for tracker `tracker_name`. `tracker_name` must refer to an `XRPositionalTracker` used as a camera. Returns an empty array if this interface is not responsible for this tracker.
- `_get_camera_projections(tracker_name: StringName, aspect: float, z_near: float, z_far: float) -> Projection[] virtual` *(since 4.8)*: Gets an array of projection matrices for each view for tracker `tracker_name`. `tracker_name` must refer to an `XRPositionalTracker` used as a camera. Returns an empty array if this interface is not responsible for this tracker.
- `_get_camera_transform() -> Transform3D virtual`: Returns the `Transform3D` that positions the `XRCamera3D` in the world.
- `_get_capabilities() -> int virtual const`: Returns the capabilities of this interface.
- `_get_color_texture() -> RID virtual`: Return color texture into which to render (if applicable).
- `_get_depth_texture() -> RID virtual`: Return depth texture into which to render (if applicable).
- `_get_name() -> StringName virtual const`: Returns the name of this interface.
- `_get_play_area() -> PackedVector3Array virtual const`: Returns a `PackedVector3Array` that represents the play areas boundaries (if applicable).
- `_get_play_area_mode() -> int virtual const`: Returns the play area mode that sets up our play area.
- `_get_projection_for_view(view: int, aspect: float, z_near: float, z_far: float) -> PackedFloat64Array virtual` **deprecated** Implement _get_camera_projections: Returns the projection matrix for the given view as a `PackedFloat64Array`.
- `_get_render_target_size() -> Vector2 virtual`: Returns the size of our render target for this interface, this overrides the size of the `Viewport` marked as the xr viewport.
- `_get_suggested_pose_names(tracker_name: StringName) -> PackedStringArray virtual const`: Returns a `PackedStringArray` with pose names configured by this interface. Note that user configuration can override this list.
- `_get_suggested_tracker_names() -> PackedStringArray virtual const`: Returns a `PackedStringArray` with tracker names configured by this interface. Note that user configuration can override this list.
- `_get_system_info() -> Dictionary virtual const` *(since 4.1)*: Returns a `Dictionary` with system information related to this interface.
- `_get_tracking_status() -> int virtual const`: Returns the current status of our tracking.
- `_get_transform_for_view(view: int, cam_transform: Transform3D) -> Transform3D virtual` **deprecated** Implement _get_camera_offsets: Returns a `Transform3D` for a given view.
- `_get_velocity_texture() -> RID virtual`: Return velocity texture into which to render (if applicable).
- `_get_view_count() -> int virtual`: Returns the number of views this interface requires, 1 for mono, 2 for stereoscopic.
- `_get_vrs_texture() -> RID virtual`
- `_get_vrs_texture_format() -> int virtual` *(since 4.5)*: Returns the format of the texture returned by `_get_vrs_texture`.
- `_initialize() -> bool virtual`: Initializes the interface, returns `true` on success.
- `_is_initialized() -> bool virtual const`: Returns `true` if this interface has been initialized.
- `_post_draw_viewport(render_target: RID, screen_rect: Rect2) -> void virtual`: Called after the XR `Viewport` draw logic has completed.
- `_pre_draw_viewport(render_target: RID) -> bool virtual`: Called if this is our primary `XRInterfaceExtension` before we start processing a `Viewport` for every active XR `Viewport`, returns `true` if that viewport should be rendered. An XR interface may return `false` if the user has taken off their headset and we can pause rendering.
- `_pre_render() -> void virtual`: Called if this `XRInterfaceExtension` is active before rendering starts. Most XR interfaces will sync tracking at this point in time.
- `_process() -> void virtual`: Called if this `XRInterfaceExtension` is active before our physics and game process is called. Most XR interfaces will update its `XRPositionalTracker`s at this point in time.
- `_set_anchor_detection_is_enabled(enabled: bool) -> void virtual`: Enables anchor detection on this interface if supported.
- `_set_play_area_mode(mode: int) -> bool virtual const`: Set the play area mode for this interface.
- `_supports_play_area_mode(mode: int) -> bool virtual const`: Returns `true` if this interface supports this play area mode.
- `_trigger_haptic_pulse(action_name: String, tracker_name: StringName, frequency: float, amplitude: float, duration_sec: float, delay_sec: float) -> void virtual`: Triggers a haptic pulse to be emitted on the specified tracker.
- `_uninitialize() -> void virtual`: Uninitialize the interface.
- `add_blit(render_target: RID, src_rect: Rect2, dst_rect: Rect2i, use_layer: bool, layer: int, apply_lens_distortion: bool, eye_center: Vector2, k1: float, k2: float, upscale: float, aspect_ratio: float) -> void`: Blits our render results to screen optionally applying lens distortion. This can only be called while processing `_commit_views`.
- `get_color_texture() -> RID`
- `get_depth_texture() -> RID`
- `get_render_target_texture(render_target: RID) -> RID`: Returns a valid `RID` for a texture to which we should render the current frame if supported by the interface.
- `get_velocity_texture() -> RID`

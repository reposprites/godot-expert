# XRInterface (Godot 4.8)

Inherits: `RefCounted`

Base class for an XR interface implementation.

## Properties

- `ar_is_anchor_detection_enabled: bool = false`: On an AR interface, `true` if anchor detection is enabled.
- `environment_blend_mode: int = 0` *(since 4.2)*: Specify how XR should blend in the environment. This is specific to certain AR and passthrough devices where camera images are blended in by the XR compositor.
- `interface_is_primary: bool = false`: `true` if this is the primary interface.
- `xr_play_area_mode: int = 0`: The play area mode for this interface.

## Methods

- `get_camera_feed_id() -> int`: If this is an AR interface that requires displaying a camera feed as the background, this method returns the feed ID in the `CameraServer` for this interface.
- `get_camera_offsets(tracker_name: StringName) -> Transform3D[]` *(since 4.8)*: Gets an array of offset transforms for each view for tracker `tracker_name`. `tracker_name` must refer to an `XRPositionalTracker` used as a camera. Returns an empty array if this interface is not responsible for this tracker.
- `get_camera_projections(tracker_name: StringName, aspect: float, near: float, far: float) -> Projection[]` *(since 4.8)*: Gets an array of projection matrices for each view for tracker `tracker_name`. `tracker_name` must refer to an `XRPositionalTracker` used as a camera. Returns an empty array if this interface is not responsible for this tracker.
- `get_capabilities() -> int const`: Returns a combination of `Capabilities` flags providing information about the capabilities of this interface.
- `get_name() -> StringName const`: Returns the name of this interface (`"OpenXR"`, `"OpenVR"`, `"OpenHMD"`, `"ARKit"`, etc.).
- `get_play_area() -> PackedVector3Array const`: Returns an array of vectors that represent the physical play area mapped to the virtual space around the `XROrigin3D` point. The points form a convex polygon that can be used to react to or visualize the play area. This returns an empty array if this feature is not supported or if the information is not yet available.
- `get_projection_for_view(view: int, aspect: float, near: float, far: float) -> Projection` **deprecated** Use get_camera_projections: Returns the projection matrix for a view/eye.
- `get_render_target_size() -> Vector2`: Returns the resolution at which we should render our intermediate results before things like lens distortion are applied by the VR platform.
- `get_supported_environment_blend_modes() -> Array`: Returns the an array of supported environment blend modes, see `XRInterface.EnvironmentBlendMode`.
- `get_system_info() -> Dictionary` *(since 4.1)*: Returns a `Dictionary` with extra system info. Interfaces are expected to return `XRRuntimeName` and `XRRuntimeVersion` providing info about the used XR runtime. Additional entries may be provided specific to an interface.
- `get_tracking_status() -> int const`: If supported, returns the status of our tracking. This will allow you to provide feedback to the user whether there are issues with positional tracking.
- `get_transform_for_view(view: int, cam_transform: Transform3D) -> Transform3D` **deprecated** Use get_camera_offsets: Returns the transform for a view/eye.
- `get_view_count() -> int`: Returns the number of views that need to be rendered for this device. 1 for Monoscopic, 2 for Stereoscopic.
- `initialize() -> bool`: Call this to initialize this interface. The first interface that is initialized is identified as the primary interface and it will be used for rendering output.
- `is_initialized() -> bool const`: Returns `true` if this interface has been initialized.
- `is_passthrough_enabled() -> bool` **deprecated** Check if `environment_blend_mode` is `XRInterface.XR_ENV_BLEND_MODE_ALPHA_BLEND`, instead.: Returns `true` if passthrough is enabled.
- `is_passthrough_supported() -> bool` **deprecated** Check that `XRInterface.XR_ENV_BLEND_MODE_ALPHA_BLEND` is supported using `get_supported_environment_blend_modes`, instead.: Returns `true` if this interface supports passthrough.
- `set_environment_blend_mode(mode: int) -> bool`: Sets the active environment blend mode.
- `set_play_area_mode(mode: int) -> bool`: Sets the active play area mode, will return `false` if the mode can't be used with this interface.
- `start_passthrough() -> bool` **deprecated** Set the `environment_blend_mode` to `XRInterface.XR_ENV_BLEND_MODE_ALPHA_BLEND`, instead.: Starts passthrough, will return `false` if passthrough couldn't be started.
- `stop_passthrough() -> void` **deprecated** Set the `environment_blend_mode` to `XRInterface.XR_ENV_BLEND_MODE_OPAQUE`, instead.: Stops passthrough.
- `supports_play_area_mode(mode: int) -> bool`: Call this to find out if a given play area mode is supported by this interface.
- `trigger_haptic_pulse(action_name: String, tracker_name: StringName, frequency: float, amplitude: float, duration_sec: float, delay_sec: float) -> void`: Triggers a haptic pulse on a device associated with this interface.
- `uninitialize() -> void`: Turns the interface off.

## Signals

- `play_area_changed(mode: int)`: Emitted when the play area is changed. This can be a result of the player resetting the boundary or entering a new play area, the player changing the play area mode, the world scale changing or the player resetting their headset orientation.

## Constants

- `XR_NONE = 0 [Capabilities]`: No XR capabilities.
- `XR_MONO = 1 [Capabilities]`: This interface can work with normal rendering output (non-HMD based AR).
- `XR_STEREO = 2 [Capabilities]`: This interface supports stereoscopic rendering.
- `XR_QUAD = 4 [Capabilities]`: This interface supports quad rendering (not yet supported by Godot).
- `XR_VR = 8 [Capabilities]`: This interface supports VR.
- `XR_AR = 16 [Capabilities]`: This interface supports AR (video background and real world tracking).
- `XR_EXTERNAL = 32 [Capabilities]`: This interface outputs to an external device. If the main viewport is used, the on screen output is an unmodified buffer of either the left or right eye (stretched if the viewport size is not changed to the same aspect ratio of `get_render_target_size`). Using a separate viewport node frees up the main viewport for other purposes.
- `XR_NORMAL_TRACKING = 0 [TrackingStatus]`: Tracking is behaving as expected.
- `XR_EXCESSIVE_MOTION = 1 [TrackingStatus]`: Tracking is hindered by excessive motion (the player is moving faster than tracking can keep up).
- `XR_INSUFFICIENT_FEATURES = 2 [TrackingStatus]`: Tracking is hindered by insufficient features, it's too dark (for camera-based tracking), player is blocked, etc.
- `XR_UNKNOWN_TRACKING = 3 [TrackingStatus]`: We don't know the status of the tracking or this interface does not provide feedback.
- `XR_NOT_TRACKING = 4 [TrackingStatus]`: Tracking is not functional (camera not plugged in or obscured, lighthouses turned off, etc.).
- `XR_PLAY_AREA_UNKNOWN = 0 [PlayAreaMode]`: Play area mode not set or not available.
- `XR_PLAY_AREA_3DOF = 1 [PlayAreaMode]`: Play area only supports orientation tracking, no positional tracking, area will center around player.
- `XR_PLAY_AREA_SITTING = 2 [PlayAreaMode]`: Player is in seated position, limited positional tracking, fixed guardian around player.
- `XR_PLAY_AREA_ROOMSCALE = 3 [PlayAreaMode]`: Player is free to move around, full positional tracking.
- `XR_PLAY_AREA_STAGE = 4 [PlayAreaMode]`: Same as `XR_PLAY_AREA_ROOMSCALE` but origin point is fixed to the center of the physical space. In this mode, system-level recentering may be disabled, requiring the use of `XRServer.center_on_hmd`.
- `XR_PLAY_AREA_CUSTOM = 2147483647 [PlayAreaMode]` *(since 4.5)*: Custom play area set by a GDExtension.
- `XR_ENV_BLEND_MODE_OPAQUE = 0 [EnvironmentBlendMode]`: Opaque blend mode. This is typically used for VR devices.
- `XR_ENV_BLEND_MODE_ADDITIVE = 1 [EnvironmentBlendMode]`: Additive blend mode. This is typically used for AR devices or VR devices with passthrough.
- `XR_ENV_BLEND_MODE_ALPHA_BLEND = 2 [EnvironmentBlendMode]`: Alpha blend mode. This is typically used for AR or VR devices with passthrough capabilities. The alpha channel controls how much of the passthrough is visible. Alpha of 0.0 means the passthrough is visible and this pixel works in ADDITIVE mode. Alpha of 1.0 means that the passthrough is not visible and this pixel works in OPAQUE mode.
- `XR_VRS_TEXTURE_FORMAT_UNIFIED = 0 [VRSTextureFormat]` *(since 4.5)*: The texture format is the same as returned by `XRVRS.make_vrs_texture`.
- `XR_VRS_TEXTURE_FORMAT_FRAGMENT_SHADING_RATE = 1 [VRSTextureFormat]` *(since 4.5)*: The texture format is the same as expected by the Vulkan `VK_KHR_fragment_shading_rate` extension.
- `XR_VRS_TEXTURE_FORMAT_FRAGMENT_DENSITY_MAP = 2 [VRSTextureFormat]` *(since 4.5)*: The texture format is the same as expected by the Vulkan `VK_EXT_fragment_density_map` extension.
- `XR_VRS_TEXTURE_FORMAT_RASTERIZATION_RATE_MAP = 3 [VRSTextureFormat]` *(since 4.8)*: The texture contains a Metal `rasterizationRateMap`, used for foveated rendering on Apple platforms. It's not a real texture, but instead an opaque wrapper for an `MTLRasterizationRateMap` object.

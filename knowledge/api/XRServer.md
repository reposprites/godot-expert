# XRServer (Godot 4.8)

Inherits: `Object`

Server for AR and VR features.

## Properties

- `camera_locked_to_origin: bool = false` *(since 4.4)*: If set to `true`, the scene will be rendered as if the camera is locked to the `XROrigin3D`.
- `primary_interface: XRInterface`: The primary `XRInterface` currently bound to the `XRServer`.
- `world_origin: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: The current origin of our tracking space in the virtual world. This is used by the renderer to properly position the camera with new tracking data.
- `world_scale: float = 1.0`: The scale of the game world compared to the real world. By default, most AR/VR platforms assume that 1 game unit corresponds to 1 real world meter.

## Methods

- `add_interface(interface: XRInterface) -> void`: Registers an `XRInterface` object.
- `add_tracker(tracker: XRTracker) -> void`: Registers a new `XRTracker` that tracks a physical object.
- `center_on_hmd(rotation_mode: int, keep_height: bool) -> void`: This is an important function to understand correctly. AR and VR platforms all handle positioning slightly differently.
- `clear_reference_frame() -> void` *(since 4.3)*: Clears the reference frame that was set by previous calls to `center_on_hmd`.
- `find_interface(name: String) -> XRInterface const`: Finds an interface by its `name`. For example, if your project uses capabilities of an AR/VR platform, you can find the interface for that platform by name and initialize it.
- `get_camera_offsets(tracker_name: StringName) -> Transform3D[]` *(since 4.8)*: Gets an array of offset transforms for each view for tracker `tracker_name`. `tracker_name` must refer to an `XRPositionalTracker` used as a camera.
- `get_camera_projections(tracker_name: StringName, aspect: float, near: float, far: float) -> Projection[]` *(since 4.8)*: Gets an array of projection matrices for each view for tracker `tracker_name`. `tracker_name` must refer to an `XRPositionalTracker` used as a camera.
- `get_hmd_transform() -> Transform3D`: Returns the primary interface's transformation.
- `get_interface(idx: int) -> XRInterface const`: Returns the interface registered at the given `idx` index in the list of interfaces.
- `get_interface_count() -> int const`: Returns the number of interfaces currently registered with the AR/VR server. If your project supports multiple AR/VR platforms, you can look through the available interface, and either present the user with a selection or simply try to initialize each interface and use the first one that returns `true`.
- `get_interfaces() -> Dictionary[] const`: Returns a list of available interfaces the ID and name of each interface.
- `get_reference_frame() -> Transform3D const`: Returns the reference frame transform. Mostly used internally and exposed for GDExtension build interfaces.
- `get_tracker(tracker_name: StringName) -> XRTracker const`: Returns the positional tracker with the given `tracker_name`.
- `get_trackers(tracker_types: int) -> Dictionary`: Returns a dictionary of trackers for `tracker_types`.
- `remove_interface(interface: XRInterface) -> void`: Removes this `interface`.
- `remove_tracker(tracker: XRTracker) -> void`: Removes this `tracker`.

## Signals

- `interface_added(interface_name: StringName)`: Emitted when a new interface has been added.
- `interface_removed(interface_name: StringName)`: Emitted when an interface is removed.
- `reference_frame_changed()` *(since 4.3)*: Emitted when the reference frame transform changes.
- `tracker_added(tracker_name: StringName, type: int)`: Emitted when a new tracker has been added. If you don't use a fixed number of controllers or if you're using `XRAnchor3D`s for an AR solution, it is important to react to this signal to add the appropriate `XRController3D` or `XRAnchor3D` nodes related to this new tracker.
- `tracker_removed(tracker_name: StringName, type: int)`: Emitted when a tracker is removed. You should remove any `XRController3D` or `XRAnchor3D` points if applicable. This is not mandatory, the nodes simply become inactive and will be made active again when a new tracker becomes available (i.e. a new controller is switched on that takes the place of the previous one).
- `tracker_updated(tracker_name: StringName, type: int)`: Emitted when an existing tracker has been updated. This can happen if the user switches controllers.
- `world_origin_changed()` *(since 4.7)*: Emitted when the world origin transform changes.

## Constants

- `TRACKER_CAMERA = 1 [TrackerType]` *(since 4.8)*: The tracker tracks the position of an XR camera (HMD, external camera, phone camera for phone based AR).
- `TRACKER_CONTROLLER = 2 [TrackerType]`: The tracker tracks the location of a controller.
- `TRACKER_BASESTATION = 4 [TrackerType]`: The tracker tracks the location of a base station.
- `TRACKER_ANCHOR = 8 [TrackerType]`: The tracker tracks the location and size of an AR anchor.
- `TRACKER_HAND = 16 [TrackerType]` *(since 4.3)*: The tracker tracks the location and joints of a hand.
- `TRACKER_BODY = 32 [TrackerType]` *(since 4.3)*: The tracker tracks the location and joints of a body.
- `TRACKER_FACE = 64 [TrackerType]` *(since 4.3)*: The tracker tracks the expressions of a face.
- `TRACKER_ANY_KNOWN = 127 [TrackerType]`: Used internally to filter trackers of any known type.
- `TRACKER_UNKNOWN = 128 [TrackerType]`: Used internally if we haven't set the tracker type yet.
- `TRACKER_ANY = 255 [TrackerType]`: Used internally to select all trackers.
- `TRACKER_HEAD = 1 [TrackerType]` **deprecated** Use TRACKER_CAMERA: The tracker tracks the location of the player's head. This is usually a location centered between the player's eyes. Note that for handheld AR devices this can be the current location of the device.
- `RESET_FULL_ROTATION = 0 [RotationMode]`: Fully reset the orientation of the HMD. Regardless of what direction the user is looking to in the real world. The user will look dead ahead in the virtual world.
- `RESET_BUT_KEEP_TILT = 1 [RotationMode]`: Resets the orientation but keeps the tilt of the device. So if we're looking down, we keep looking down but heading will be reset.
- `DONT_RESET_ROTATION = 2 [RotationMode]`: Does not reset the orientation of the HMD, only the position of the player gets centered.

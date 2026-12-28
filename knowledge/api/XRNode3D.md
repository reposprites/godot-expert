# XRNode3D (Godot 4.8)

Inherits: `Node3D`

A 3D node that has its position automatically updated by the `XRServer`.

## Properties

- `physics_interpolation_mode: int = 2` *(since 4.4)*
- `pose: StringName = &"default"`: The name of the pose we're bound to. Which poses a tracker supports is not known during design time.
- `show_when_tracked: bool = false` *(since 4.3)*: Enables showing the node when tracking starts, and hiding the node when tracking is lost.
- `tracker: StringName = &""`: The name of the tracker we're bound to. Which trackers are available is not known during design time.

## Methods

- `get_has_tracking_data() -> bool const`: Returns `true` if the `tracker` has current tracking data for the `pose` being tracked.
- `get_is_active() -> bool const`: Returns `true` if the `tracker` has been registered and the `pose` is being tracked.
- `get_pose() -> XRPose`: Returns the `XRPose` containing the current state of the pose being tracked. This gives access to additional properties of this pose.
- `trigger_haptic_pulse(action_name: String, frequency: float, amplitude: float, duration_sec: float, delay_sec: float) -> void`: Triggers a haptic pulse on a device associated with this interface.

## Signals

- `tracking_changed(tracking: bool)` *(since 4.2)*: Emitted when the `tracker` starts or stops receiving updated tracking data for the `pose` being tracked. The `tracking` argument indicates whether the tracker is getting updated tracking data.

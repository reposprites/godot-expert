# XRPositionalTracker (Godot 4.8)

Inherits: `XRTracker`

A tracked object.

## Properties

- `hand: int = 0`: Defines which hand this tracker relates to.
- `profile: String = ""`: The profile associated with this tracker, interface dependent but will indicate the type of controller being tracked.

## Methods

- `get_input(name: StringName) -> Variant const` **deprecated** Use through `XRControllerTracker`.: Returns an input for this tracker. It can return a boolean, float or `Vector2` value depending on whether the input is a button, trigger or thumbstick/thumbpad.
- `get_pose(name: StringName) -> XRPose const`: Returns the current `XRPose` state object for the bound `name` pose.
- `has_pose(name: StringName) -> bool const`: Returns `true` if the tracker is available and is currently tracking the bound `name` pose.
- `invalidate_pose(name: StringName) -> void`: Marks this pose as invalid, we don't clear the last reported state but it allows users to decide if trackers need to be hidden if we lose tracking or just remain at their last known position.
- `set_input(name: StringName, value: Variant) -> void` **deprecated** Use through `XRControllerTracker`.: Changes the value for the given input. This method is called by an `XRInterface` implementation and should not be used directly.
- `set_pose(name: StringName, transform: Transform3D, linear_velocity: Vector3, angular_velocity: Vector3, tracking_confidence: int) -> void`: Sets the transform, linear velocity, angular velocity and tracking confidence for the given pose. This method is called by an `XRInterface` implementation and should not be used directly.

## Signals

- `button_pressed(action_name: String)`: Emitted when a button on this tracker is pressed. Note that many XR runtimes allow other inputs to be mapped to buttons.
- `button_released(action_name: String)`: Emitted when a button on this tracker is released.
- `input_float_changed(action_name: String, value: float)`: Emitted when a trigger or similar input on this tracker changes value.
- `input_vector2_changed(action_name: String, vector: Vector2)`: Emitted when a thumbstick or thumbpad on this tracker moves.
- `pose_changed(pose: XRPose)`: Emitted when the state of a pose tracked by this tracker changes.
- `pose_lost_tracking(pose: XRPose)` *(since 4.2)*: Emitted when a pose tracked by this tracker stops getting updated tracking data.
- `profile_changed(role: String)`: Emitted when the profile of our tracker changes.

## Constants

- `TRACKER_HAND_UNKNOWN = 0 [TrackerHand]`: The hand this tracker is held in is unknown or not applicable.
- `TRACKER_HAND_LEFT = 1 [TrackerHand]`: This tracker is the left hand controller.
- `TRACKER_HAND_RIGHT = 2 [TrackerHand]`: This tracker is the right hand controller.
- `TRACKER_HAND_MAX = 3 [TrackerHand]` *(since 4.3)*: Represents the size of the `TrackerHand` enum.

## Removed (do NOT use, old AI training data may still suggest these)

- `description: String = ""` (last seen in 4.2)
- `name: StringName = &"Unknown"` (last seen in 4.2)
- `type: int = 128` (last seen in 4.2)

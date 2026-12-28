# XRPose (Godot 4.8)

Inherits: `RefCounted`

This object contains all data related to a pose on a tracked object.

## Properties

- `angular_velocity: Vector3 = Vector3(0, 0, 0)`: The angular velocity for this pose.
- `has_tracking_data: bool = false`: If `true` our tracking data is up to date. If `false` we're no longer receiving new tracking data and our state is whatever that last valid state was.
- `linear_velocity: Vector3 = Vector3(0, 0, 0)`: The linear velocity of this pose.
- `name: StringName = &""`: The name of this pose. Usually, this name is derived from an action map set up by the user. Godot also suggests some pose names that `XRInterface` objects are expected to implement:
- `tracking_confidence: int = 0`: The tracking confidence for this pose, provides insight on how accurate the spatial positioning of this record is.
- `transform: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: The transform containing the original and transform as reported by the XR runtime.

## Methods

- `get_adjusted_transform() -> Transform3D const`: Returns the `transform` with world scale and our reference frame applied. This is the transform used to position `XRNode3D` objects.

## Constants

- `XR_TRACKING_CONFIDENCE_NONE = 0 [TrackingConfidence]`: No tracking information is available for this pose.
- `XR_TRACKING_CONFIDENCE_LOW = 1 [TrackingConfidence]`: Tracking information may be inaccurate or estimated. For example, with inside out tracking this would indicate a controller may be (partially) obscured.
- `XR_TRACKING_CONFIDENCE_HIGH = 2 [TrackingConfidence]`: Tracking information is considered accurate and up to date.

# XRHandTracker (Godot 4.8)

Inherits: `XRPositionalTracker`
New in 4.3

A tracked hand in XR.

## Properties

- `hand: int = 1`
- `hand_tracking_source: int = 0`: The source of the hand tracking data.
- `has_tracking_data: bool = false`: If `true`, the hand tracking data is valid.
- `type: int = 16`

## Methods

- `get_hand_joint_angular_velocity(joint: int) -> Vector3 const`: Returns the angular velocity for the given hand joint.
- `get_hand_joint_flags(joint: int) -> int const`: Returns flags about the validity of the tracking data for the given hand joint.
- `get_hand_joint_linear_velocity(joint: int) -> Vector3 const`: Returns the linear velocity for the given hand joint.
- `get_hand_joint_radius(joint: int) -> float const`: Returns the radius of the given hand joint.
- `get_hand_joint_transform(joint: int) -> Transform3D const`: Returns the transform for the given hand joint.
- `set_hand_joint_angular_velocity(joint: int, angular_velocity: Vector3) -> void`: Sets the angular velocity for the given hand joint.
- `set_hand_joint_flags(joint: int, flags: int) -> void`: Sets flags about the validity of the tracking data for the given hand joint.
- `set_hand_joint_linear_velocity(joint: int, linear_velocity: Vector3) -> void`: Sets the linear velocity for the given hand joint.
- `set_hand_joint_radius(joint: int, radius: float) -> void`: Sets the radius of the given hand joint.
- `set_hand_joint_transform(joint: int, transform: Transform3D) -> void`: Sets the transform for the given hand joint.

## Constants

- `HAND_TRACKING_SOURCE_UNKNOWN = 0 [HandTrackingSource]`: The source of hand tracking data is unknown.
- `HAND_TRACKING_SOURCE_UNOBSTRUCTED = 1 [HandTrackingSource]`: The source of hand tracking data is unobstructed, meaning that an accurate method of hand tracking is used. These include optical hand tracking, data gloves, etc.
- `HAND_TRACKING_SOURCE_CONTROLLER = 2 [HandTrackingSource]`: The source of hand tracking data is a controller, meaning that joint positions are inferred from controller inputs.
- `HAND_TRACKING_SOURCE_NOT_TRACKED = 3 [HandTrackingSource]` *(since 4.4)*: No hand tracking data is tracked, this either means the hand is obscured, the controller is turned off, or tracking is not supported for the current input type.
- `HAND_TRACKING_SOURCE_MAX = 4 [HandTrackingSource]`: Represents the size of the `HandTrackingSource` enum.
- `HAND_JOINT_PALM = 0 [HandJoint]`: Palm joint.
- `HAND_JOINT_WRIST = 1 [HandJoint]`: Wrist joint.
- `HAND_JOINT_THUMB_METACARPAL = 2 [HandJoint]`: Thumb metacarpal joint.
- `HAND_JOINT_THUMB_PHALANX_PROXIMAL = 3 [HandJoint]`: Thumb phalanx proximal joint.
- `HAND_JOINT_THUMB_PHALANX_DISTAL = 4 [HandJoint]`: Thumb phalanx distal joint.
- `HAND_JOINT_THUMB_TIP = 5 [HandJoint]`: Thumb tip joint.
- `HAND_JOINT_INDEX_FINGER_METACARPAL = 6 [HandJoint]`: Index finger metacarpal joint.
- `HAND_JOINT_INDEX_FINGER_PHALANX_PROXIMAL = 7 [HandJoint]`: Index finger phalanx proximal joint.
- `HAND_JOINT_INDEX_FINGER_PHALANX_INTERMEDIATE = 8 [HandJoint]`: Index finger phalanx intermediate joint.
- `HAND_JOINT_INDEX_FINGER_PHALANX_DISTAL = 9 [HandJoint]`: Index finger phalanx distal joint.
- `HAND_JOINT_INDEX_FINGER_TIP = 10 [HandJoint]`: Index finger tip joint.
- `HAND_JOINT_MIDDLE_FINGER_METACARPAL = 11 [HandJoint]`: Middle finger metacarpal joint.
- `HAND_JOINT_MIDDLE_FINGER_PHALANX_PROXIMAL = 12 [HandJoint]`: Middle finger phalanx proximal joint.
- `HAND_JOINT_MIDDLE_FINGER_PHALANX_INTERMEDIATE = 13 [HandJoint]`: Middle finger phalanx intermediate joint.
- `HAND_JOINT_MIDDLE_FINGER_PHALANX_DISTAL = 14 [HandJoint]`: Middle finger phalanx distal joint.
- `HAND_JOINT_MIDDLE_FINGER_TIP = 15 [HandJoint]`: Middle finger tip joint.
- `HAND_JOINT_RING_FINGER_METACARPAL = 16 [HandJoint]`: Ring finger metacarpal joint.
- `HAND_JOINT_RING_FINGER_PHALANX_PROXIMAL = 17 [HandJoint]`: Ring finger phalanx proximal joint.
- `HAND_JOINT_RING_FINGER_PHALANX_INTERMEDIATE = 18 [HandJoint]`: Ring finger phalanx intermediate joint.
- `HAND_JOINT_RING_FINGER_PHALANX_DISTAL = 19 [HandJoint]`: Ring finger phalanx distal joint.
- `HAND_JOINT_RING_FINGER_TIP = 20 [HandJoint]`: Ring finger tip joint.
- `HAND_JOINT_PINKY_FINGER_METACARPAL = 21 [HandJoint]`: Pinky finger metacarpal joint.
- `HAND_JOINT_PINKY_FINGER_PHALANX_PROXIMAL = 22 [HandJoint]`: Pinky finger phalanx proximal joint.
- `HAND_JOINT_PINKY_FINGER_PHALANX_INTERMEDIATE = 23 [HandJoint]`: Pinky finger phalanx intermediate joint.
- `HAND_JOINT_PINKY_FINGER_PHALANX_DISTAL = 24 [HandJoint]`: Pinky finger phalanx distal joint.
- `HAND_JOINT_PINKY_FINGER_TIP = 25 [HandJoint]`: Pinky finger tip joint.
- `HAND_JOINT_MAX = 26 [HandJoint]`: Represents the size of the `HandJoint` enum.
- `HAND_JOINT_FLAG_ORIENTATION_VALID = 1 [HandJointFlags]`: The hand joint's orientation data is valid.
- `HAND_JOINT_FLAG_ORIENTATION_TRACKED = 2 [HandJointFlags]`: The hand joint's orientation is actively tracked. May not be set if tracking has been temporarily lost.
- `HAND_JOINT_FLAG_POSITION_VALID = 4 [HandJointFlags]`: The hand joint's position data is valid.
- `HAND_JOINT_FLAG_POSITION_TRACKED = 8 [HandJointFlags]`: The hand joint's position is actively tracked. May not be set if tracking has been temporarily lost.
- `HAND_JOINT_FLAG_LINEAR_VELOCITY_VALID = 16 [HandJointFlags]`: The hand joint's linear velocity data is valid.
- `HAND_JOINT_FLAG_ANGULAR_VELOCITY_VALID = 32 [HandJointFlags]`: The hand joint's angular velocity data is valid.

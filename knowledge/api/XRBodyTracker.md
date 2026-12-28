# XRBodyTracker (Godot 4.8)

Inherits: `XRPositionalTracker`
New in 4.3

A tracked body in XR.

## Properties

- `body_flags: int = 0`: The type of body tracking data captured.
- `has_tracking_data: bool = false`: If `true`, the body tracking data is valid.
- `type: int = 32`

## Methods

- `get_joint_flags(joint: int) -> int const`: Returns flags about the validity of the tracking data for the given body joint.
- `get_joint_transform(joint: int) -> Transform3D const`: Returns the transform for the given body joint.
- `set_joint_flags(joint: int, flags: int) -> void`: Sets flags about the validity of the tracking data for the given body joint.
- `set_joint_transform(joint: int, transform: Transform3D) -> void`: Sets the transform for the given body joint.

## Constants

- `BODY_FLAG_UPPER_BODY_SUPPORTED = 1 [BodyFlags]`: Upper body tracking supported.
- `BODY_FLAG_LOWER_BODY_SUPPORTED = 2 [BodyFlags]`: Lower body tracking supported.
- `BODY_FLAG_HANDS_SUPPORTED = 4 [BodyFlags]`: Hand tracking supported.
- `JOINT_ROOT = 0 [Joint]`: Root joint.
- `JOINT_HIPS = 1 [Joint]`: Hips joint.
- `JOINT_SPINE = 2 [Joint]`: Spine joint.
- `JOINT_CHEST = 3 [Joint]`: Chest joint.
- `JOINT_UPPER_CHEST = 4 [Joint]`: Upper chest joint.
- `JOINT_NECK = 5 [Joint]`: Neck joint.
- `JOINT_HEAD = 6 [Joint]`: Head joint.
- `JOINT_HEAD_TIP = 7 [Joint]`: Head tip joint.
- `JOINT_LEFT_SHOULDER = 8 [Joint]`: Left shoulder joint.
- `JOINT_LEFT_UPPER_ARM = 9 [Joint]`: Left upper arm joint.
- `JOINT_LEFT_LOWER_ARM = 10 [Joint]`: Left lower arm joint.
- `JOINT_RIGHT_SHOULDER = 11 [Joint]`: Right shoulder joint.
- `JOINT_RIGHT_UPPER_ARM = 12 [Joint]`: Right upper arm joint.
- `JOINT_RIGHT_LOWER_ARM = 13 [Joint]`: Right lower arm joint.
- `JOINT_LEFT_UPPER_LEG = 14 [Joint]`: Left upper leg joint.
- `JOINT_LEFT_LOWER_LEG = 15 [Joint]`: Left lower leg joint.
- `JOINT_LEFT_FOOT = 16 [Joint]`: Left foot joint.
- `JOINT_LEFT_TOES = 17 [Joint]`: Left toes joint.
- `JOINT_RIGHT_UPPER_LEG = 18 [Joint]`: Right upper leg joint.
- `JOINT_RIGHT_LOWER_LEG = 19 [Joint]`: Right lower leg joint.
- `JOINT_RIGHT_FOOT = 20 [Joint]`: Right foot joint.
- `JOINT_RIGHT_TOES = 21 [Joint]`: Right toes joint.
- `JOINT_LEFT_HAND = 22 [Joint]`: Left hand joint.
- `JOINT_LEFT_PALM = 23 [Joint]`: Left palm joint.
- `JOINT_LEFT_WRIST = 24 [Joint]`: Left wrist joint.
- `JOINT_LEFT_THUMB_METACARPAL = 25 [Joint]`: Left thumb metacarpal joint.
- `JOINT_LEFT_THUMB_PHALANX_PROXIMAL = 26 [Joint]`: Left thumb phalanx proximal joint.
- `JOINT_LEFT_THUMB_PHALANX_DISTAL = 27 [Joint]`: Left thumb phalanx distal joint.
- `JOINT_LEFT_THUMB_TIP = 28 [Joint]`: Left thumb tip joint.
- `JOINT_LEFT_INDEX_FINGER_METACARPAL = 29 [Joint]`: Left index finger metacarpal joint.
- `JOINT_LEFT_INDEX_FINGER_PHALANX_PROXIMAL = 30 [Joint]`: Left index finger phalanx proximal joint.
- `JOINT_LEFT_INDEX_FINGER_PHALANX_INTERMEDIATE = 31 [Joint]`: Left index finger phalanx intermediate joint.
- `JOINT_LEFT_INDEX_FINGER_PHALANX_DISTAL = 32 [Joint]`: Left index finger phalanx distal joint.
- `JOINT_LEFT_INDEX_FINGER_TIP = 33 [Joint]`: Left index finger tip joint.
- `JOINT_LEFT_MIDDLE_FINGER_METACARPAL = 34 [Joint]`: Left middle finger metacarpal joint.
- `JOINT_LEFT_MIDDLE_FINGER_PHALANX_PROXIMAL = 35 [Joint]`: Left middle finger phalanx proximal joint.
- `JOINT_LEFT_MIDDLE_FINGER_PHALANX_INTERMEDIATE = 36 [Joint]`: Left middle finger phalanx intermediate joint.
- `JOINT_LEFT_MIDDLE_FINGER_PHALANX_DISTAL = 37 [Joint]`: Left middle finger phalanx distal joint.
- `JOINT_LEFT_MIDDLE_FINGER_TIP = 38 [Joint]`: Left middle finger tip joint.
- `JOINT_LEFT_RING_FINGER_METACARPAL = 39 [Joint]`: Left ring finger metacarpal joint.
- `JOINT_LEFT_RING_FINGER_PHALANX_PROXIMAL = 40 [Joint]`: Left ring finger phalanx proximal joint.
- `JOINT_LEFT_RING_FINGER_PHALANX_INTERMEDIATE = 41 [Joint]`: Left ring finger phalanx intermediate joint.
- `JOINT_LEFT_RING_FINGER_PHALANX_DISTAL = 42 [Joint]`: Left ring finger phalanx distal joint.
- `JOINT_LEFT_RING_FINGER_TIP = 43 [Joint]`: Left ring finger tip joint.
- `JOINT_LEFT_PINKY_FINGER_METACARPAL = 44 [Joint]`: Left pinky finger metacarpal joint.
- `JOINT_LEFT_PINKY_FINGER_PHALANX_PROXIMAL = 45 [Joint]`: Left pinky finger phalanx proximal joint.
- `JOINT_LEFT_PINKY_FINGER_PHALANX_INTERMEDIATE = 46 [Joint]`: Left pinky finger phalanx intermediate joint.
- `JOINT_LEFT_PINKY_FINGER_PHALANX_DISTAL = 47 [Joint]`: Left pinky finger phalanx distal joint.
- `JOINT_LEFT_PINKY_FINGER_TIP = 48 [Joint]`: Left pinky finger tip joint.
- `JOINT_RIGHT_HAND = 49 [Joint]`: Right hand joint.
- `JOINT_RIGHT_PALM = 50 [Joint]`: Right palm joint.
- `JOINT_RIGHT_WRIST = 51 [Joint]`: Right wrist joint.
- `JOINT_RIGHT_THUMB_METACARPAL = 52 [Joint]`: Right thumb metacarpal joint.
- `JOINT_RIGHT_THUMB_PHALANX_PROXIMAL = 53 [Joint]`: Right thumb phalanx proximal joint.
- `JOINT_RIGHT_THUMB_PHALANX_DISTAL = 54 [Joint]`: Right thumb phalanx distal joint.
- `JOINT_RIGHT_THUMB_TIP = 55 [Joint]`: Right thumb tip joint.
- `JOINT_RIGHT_INDEX_FINGER_METACARPAL = 56 [Joint]`: Right index finger metacarpal joint.
- `JOINT_RIGHT_INDEX_FINGER_PHALANX_PROXIMAL = 57 [Joint]`: Right index finger phalanx proximal joint.
- `JOINT_RIGHT_INDEX_FINGER_PHALANX_INTERMEDIATE = 58 [Joint]`: Right index finger phalanx intermediate joint.
- `JOINT_RIGHT_INDEX_FINGER_PHALANX_DISTAL = 59 [Joint]`: Right index finger phalanx distal joint.
- `JOINT_RIGHT_INDEX_FINGER_TIP = 60 [Joint]`: Right index finger tip joint.
- `JOINT_RIGHT_MIDDLE_FINGER_METACARPAL = 61 [Joint]`: Right middle finger metacarpal joint.
- `JOINT_RIGHT_MIDDLE_FINGER_PHALANX_PROXIMAL = 62 [Joint]`: Right middle finger phalanx proximal joint.
- `JOINT_RIGHT_MIDDLE_FINGER_PHALANX_INTERMEDIATE = 63 [Joint]`: Right middle finger phalanx intermediate joint.
- `JOINT_RIGHT_MIDDLE_FINGER_PHALANX_DISTAL = 64 [Joint]`: Right middle finger phalanx distal joint.
- `JOINT_RIGHT_MIDDLE_FINGER_TIP = 65 [Joint]`: Right middle finger tip joint.
- `JOINT_RIGHT_RING_FINGER_METACARPAL = 66 [Joint]`: Right ring finger metacarpal joint.
- `JOINT_RIGHT_RING_FINGER_PHALANX_PROXIMAL = 67 [Joint]`: Right ring finger phalanx proximal joint.
- `JOINT_RIGHT_RING_FINGER_PHALANX_INTERMEDIATE = 68 [Joint]`: Right ring finger phalanx intermediate joint.
- `JOINT_RIGHT_RING_FINGER_PHALANX_DISTAL = 69 [Joint]`: Right ring finger phalanx distal joint.
- `JOINT_RIGHT_RING_FINGER_TIP = 70 [Joint]`: Right ring finger tip joint.
- `JOINT_RIGHT_PINKY_FINGER_METACARPAL = 71 [Joint]`: Right pinky finger metacarpal joint.
- `JOINT_RIGHT_PINKY_FINGER_PHALANX_PROXIMAL = 72 [Joint]`: Right pinky finger phalanx proximal joint.
- `JOINT_RIGHT_PINKY_FINGER_PHALANX_INTERMEDIATE = 73 [Joint]`: Right pinky finger phalanx intermediate joint.
- `JOINT_RIGHT_PINKY_FINGER_PHALANX_DISTAL = 74 [Joint]`: Right pinky finger phalanx distal joint.
- `JOINT_RIGHT_PINKY_FINGER_TIP = 75 [Joint]`: Right pinky finger tip joint.
- `JOINT_LOWER_CHEST = 76 [Joint]` *(since 4.5)*: Lower chest joint.
- `JOINT_LEFT_SCAPULA = 77 [Joint]` *(since 4.5)*: Left scapula joint.
- `JOINT_LEFT_WRIST_TWIST = 78 [Joint]` *(since 4.5)*: Left wrist twist joint.
- `JOINT_RIGHT_SCAPULA = 79 [Joint]` *(since 4.5)*: Right scapula joint.
- `JOINT_RIGHT_WRIST_TWIST = 80 [Joint]` *(since 4.5)*: Right wrist twist joint.
- `JOINT_LEFT_FOOT_TWIST = 81 [Joint]` *(since 4.5)*: Left foot twist joint.
- `JOINT_LEFT_HEEL = 82 [Joint]` *(since 4.5)*: Left heel joint.
- `JOINT_LEFT_MIDDLE_FOOT = 83 [Joint]` *(since 4.5)*: Left middle foot joint.
- `JOINT_RIGHT_FOOT_TWIST = 84 [Joint]` *(since 4.5)*: Right foot twist joint.
- `JOINT_RIGHT_HEEL = 85 [Joint]` *(since 4.5)*: Right heel joint.
- `JOINT_RIGHT_MIDDLE_FOOT = 86 [Joint]` *(since 4.5)*: Right middle foot joint.
- `JOINT_MAX = 87 [Joint]`: Represents the size of the `Joint` enum.
- `JOINT_FLAG_ORIENTATION_VALID = 1 [JointFlags]`: The joint's orientation data is valid.
- `JOINT_FLAG_ORIENTATION_TRACKED = 2 [JointFlags]`: The joint's orientation is actively tracked. May not be set if tracking has been temporarily lost.
- `JOINT_FLAG_POSITION_VALID = 4 [JointFlags]`: The joint's position data is valid.
- `JOINT_FLAG_POSITION_TRACKED = 8 [JointFlags]`: The joint's position is actively tracked. May not be set if tracking has been temporarily lost.

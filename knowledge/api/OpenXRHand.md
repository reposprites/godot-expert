# OpenXRHand (Godot 4.8)

Inherits: `Node3D`
**Deprecated**: Use `XRHandModifier3D` instead.

Node supporting hand and finger tracking in OpenXR.

## Properties

- `bone_update: int = 0` *(since 4.3)*: Specify the type of updates to perform on the bone.
- `hand: int = 0`: Specifies whether this node tracks the left or right hand of the player.
- `hand_skeleton: NodePath = NodePath("")`: Set a `Skeleton3D` node for which the pose positions will be updated.
- `motion_range: int = 0`: Set the motion range (if supported) limiting the hand motion.
- `skeleton_rig: int = 0` *(since 4.3)*: Set the type of skeleton rig the `hand_skeleton` is compliant with.

## Constants

- `HAND_LEFT = 0 [Hands]`: Tracking the player's left hand.
- `HAND_RIGHT = 1 [Hands]`: Tracking the player's right hand.
- `HAND_MAX = 2 [Hands]`: Maximum supported hands.
- `MOTION_RANGE_UNOBSTRUCTED = 0 [MotionRange]`: When player grips, hand skeleton will form a full fist.
- `MOTION_RANGE_CONFORM_TO_CONTROLLER = 1 [MotionRange]`: When player grips, hand skeleton conforms to the controller the player is holding.
- `MOTION_RANGE_MAX = 2 [MotionRange]`: Maximum supported motion ranges.
- `SKELETON_RIG_OPENXR = 0 [SkeletonRig]` *(since 4.3)*: An OpenXR compliant skeleton.
- `SKELETON_RIG_HUMANOID = 1 [SkeletonRig]` *(since 4.3)*: A `SkeletonProfileHumanoid` compliant skeleton.
- `SKELETON_RIG_MAX = 2 [SkeletonRig]` *(since 4.3)*: Maximum supported hands.
- `BONE_UPDATE_FULL = 0 [BoneUpdate]` *(since 4.3)*: The skeletons bones are fully updated (both position and rotation) to match the tracked bones.
- `BONE_UPDATE_ROTATION_ONLY = 1 [BoneUpdate]` *(since 4.3)*: The skeletons bones are only rotated to align with the tracked bones, preserving bone length.
- `BONE_UPDATE_MAX = 2 [BoneUpdate]` *(since 4.3)*: Maximum supported bone update mode.

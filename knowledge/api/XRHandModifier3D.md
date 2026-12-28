# XRHandModifier3D (Godot 4.8)

Inherits: `SkeletonModifier3D`
New in 4.3

A node for driving hand meshes from `XRHandTracker` data.

## Properties

- `bone_update: int = 0`: Specifies the type of updates to perform on the bones.
- `hand_tracker: StringName = &"/user/hand_tracker/left"`: The name of the `XRHandTracker` registered with `XRServer` to obtain the hand tracking data from.

## Constants

- `BONE_UPDATE_FULL = 0 [BoneUpdate]`: The skeleton's bones are fully updated (both position and rotation) to match the tracked bones.
- `BONE_UPDATE_ROTATION_ONLY = 1 [BoneUpdate]`: The skeleton's bones are only rotated to align with the tracked bones, preserving bone length.
- `BONE_UPDATE_MAX = 2 [BoneUpdate]`: Represents the size of the `BoneUpdate` enum.

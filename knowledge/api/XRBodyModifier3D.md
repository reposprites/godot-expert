# XRBodyModifier3D (Godot 4.8)

Inherits: `SkeletonModifier3D`
New in 4.3

A node for driving body meshes from `XRBodyTracker` data.

## Properties

- `body_tracker: StringName = &"/user/body_tracker"`: The name of the `XRBodyTracker` registered with `XRServer` to obtain the body tracking data from.
- `body_update: int = 7`: Specifies the body parts to update.
- `bone_update: int = 0`: Specifies the type of updates to perform on the bones.

## Constants

- `BODY_UPDATE_UPPER_BODY = 1 [BodyUpdate]`: The skeleton's upper body joints are updated.
- `BODY_UPDATE_LOWER_BODY = 2 [BodyUpdate]`: The skeleton's lower body joints are updated.
- `BODY_UPDATE_HANDS = 4 [BodyUpdate]`: The skeleton's hand joints are updated.
- `BONE_UPDATE_FULL = 0 [BoneUpdate]`: The skeleton's bones are fully updated (both position and rotation) to match the tracked bones.
- `BONE_UPDATE_ROTATION_ONLY = 1 [BoneUpdate]`: The skeleton's bones are only rotated to align with the tracked bones, preserving bone length.
- `BONE_UPDATE_MAX = 2 [BoneUpdate]`: Represents the size of the `BoneUpdate` enum.

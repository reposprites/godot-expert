# BoneMap (Godot 4.8)

Inherits: `Resource`

Describes a mapping of bone names for retargeting `Skeleton3D` into common names defined by a `SkeletonProfile`.

## Properties

- `profile: SkeletonProfile`: A `SkeletonProfile` of the mapping target. Key names in the `BoneMap` are synchronized with it.

## Methods

- `find_profile_bone_name(skeleton_bone_name: StringName) -> StringName const`: Returns a profile bone name having `skeleton_bone_name`. If not found, an empty `StringName` will be returned.
- `get_skeleton_bone_name(profile_bone_name: StringName) -> StringName const`: Returns a skeleton bone name is mapped to `profile_bone_name`.
- `set_skeleton_bone_name(profile_bone_name: StringName, skeleton_bone_name: StringName) -> void`: Maps a skeleton bone name to `profile_bone_name`.

## Signals

- `bone_map_updated()`: This signal is emitted when change the key value in the `BoneMap`. This is used to validate mapping and to update `BoneMap` editor.
- `profile_updated()`: This signal is emitted when change the value in profile or change the reference of profile. This is used to update key names in the `BoneMap` and to redraw the `BoneMap` editor.

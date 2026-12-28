# BoneConstraint3D (Godot 4.8)

Inherits: `SkeletonModifier3D`
New in 4.5

A node that may modify Skeleton3D's bone with associating the two bones.

## Methods

- `clear_setting() -> void`: Clear all settings.
- `get_amount(index: int) -> float const`: Returns the apply amount of the setting at `index`.
- `get_apply_bone(index: int) -> int const`: Returns the apply bone of the setting at `index`. This bone will be modified.
- `get_apply_bone_name(index: int) -> String const`: Returns the apply bone name of the setting at `index`. This bone will be modified.
- `get_reference_bone(index: int) -> int const`: Returns the reference bone of the setting at `index`.
- `get_reference_bone_name(index: int) -> String const`: Returns the reference bone name of the setting at `index`.
- `get_reference_node(index: int) -> NodePath const` *(since 4.6)*: Returns the reference node path of the setting at `index`.
- `get_reference_type(index: int) -> int const` *(since 4.6)*: Returns the reference target type of the setting at `index`. See also `ReferenceType`.
- `get_setting_count() -> int const`: Returns the number of settings in the modifier.
- `set_amount(index: int, amount: float) -> void`: Sets the apply amount of the setting at `index` to `amount`.
- `set_apply_bone(index: int, bone: int) -> void`: Sets the apply bone of the setting at `index` to `bone`. This bone will be modified.
- `set_apply_bone_name(index: int, bone_name: String) -> void`: Sets the apply bone of the setting at `index` to `bone_name`. This bone will be modified.
- `set_reference_bone(index: int, bone: int) -> void`: Sets the reference bone of the setting at `index` to `bone`.
- `set_reference_bone_name(index: int, bone_name: String) -> void`: Sets the reference bone of the setting at `index` to `bone_name`.
- `set_reference_node(index: int, node: NodePath) -> void` *(since 4.6)*: Sets the reference node path of the setting at `index` to `node`.
- `set_reference_type(index: int, type: int) -> void` *(since 4.6)*: Sets the reference target type of the setting at `index` to `type`. See also `ReferenceType`.
- `set_setting_count(count: int) -> void`: Sets the number of settings in the modifier.

## Constants

- `REFERENCE_TYPE_BONE = 0 [ReferenceType]` *(since 4.6)*: The reference target is a bone. In this case, the reference target space is local space.
- `REFERENCE_TYPE_NODE = 1 [ReferenceType]` *(since 4.6)*: The reference target is a `Node3D`. In this case, the reference target space is model space.

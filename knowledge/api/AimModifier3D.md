# AimModifier3D (Godot 4.8)

Inherits: `BoneConstraint3D`
New in 4.5

The `AimModifier3D` rotates a bone to look at a reference bone.

## Properties

- `setting_count: int = 0`: The number of settings in the modifier.

## Methods

- `get_forward_axis(index: int) -> int const`: Returns the forward axis of the bone.
- `get_primary_rotation_axis(index: int) -> int const`: Returns the axis of the first rotation. It is enabled only if `is_using_euler` is `true`.
- `is_relative(index: int) -> bool const` *(since 4.6)*: Returns `true` if the relative option is enabled in the setting at `index`.
- `is_using_euler(index: int) -> bool const`: Returns `true` if it provides rotation with using euler.
- `is_using_secondary_rotation(index: int) -> bool const`: Returns `true` if it provides rotation by two axes. It is enabled only if `is_using_euler` is `true`.
- `set_forward_axis(index: int, axis: int) -> void`: Sets the forward axis of the bone.
- `set_primary_rotation_axis(index: int, axis: int) -> void`: Sets the axis of the first rotation. It is enabled only if `is_using_euler` is `true`.
- `set_relative(index: int, enabled: bool) -> void` *(since 4.6)*: Sets relative option in the setting at `index` to `enabled`.
- `set_use_euler(index: int, enabled: bool) -> void`: If sets `enabled` to `true`, it provides rotation with using euler.
- `set_use_secondary_rotation(index: int, enabled: bool) -> void`: If sets `enabled` to `true`, it provides rotation by two axes. It is enabled only if `is_using_euler` is `true`.

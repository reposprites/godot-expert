# ConvertTransformModifier3D (Godot 4.8)

Inherits: `BoneConstraint3D`
New in 4.5

A `SkeletonModifier3D` that apply transform to the bone which converted from reference.

## Properties

- `setting_count: int = 0`: The number of settings in the modifier.

## Methods

- `get_apply_axis(index: int) -> int const`: Returns the axis of the remapping destination transform.
- `get_apply_range_max(index: int) -> float const`: Returns the maximum value of the remapping destination range.
- `get_apply_range_min(index: int) -> float const`: Returns the minimum value of the remapping destination range.
- `get_apply_transform_mode(index: int) -> int const`: Returns the operation of the remapping destination transform.
- `get_reference_axis(index: int) -> int const`: Returns the axis of the remapping source transform.
- `get_reference_range_max(index: int) -> float const`: Returns the maximum value of the remapping source range.
- `get_reference_range_min(index: int) -> float const`: Returns the minimum value of the remapping source range.
- `get_reference_transform_mode(index: int) -> int const`: Returns the operation of the remapping source transform.
- `is_additive(index: int) -> bool const`: Returns `true` if the additive option is enabled in the setting at `index`.
- `is_global(index: int) -> bool const` *(since 4.8)*: Returns `true` if the global option is enabled in the setting at `index`.
- `is_relative(index: int) -> bool const`: Returns `true` if the relative option is enabled in the setting at `index`.
- `set_additive(index: int, enabled: bool) -> void`: Sets additive option in the setting at `index` to `enabled`. This mainly affects the process of applying transform to the `BoneConstraint3D.set_apply_bone`.
- `set_apply_axis(index: int, axis: int) -> void`: Sets the axis of the remapping destination transform.
- `set_apply_range_max(index: int, range_max: float) -> void`: Sets the maximum value of the remapping destination range.
- `set_apply_range_min(index: int, range_min: float) -> void`: Sets the minimum value of the remapping destination range.
- `set_apply_transform_mode(index: int, transform_mode: int) -> void`: Sets the operation of the remapping destination transform.
- `set_global(index: int, enabled: bool) -> void` *(since 4.8)*: Sets the global option in the setting at `index` to `enabled`.
- `set_reference_axis(index: int, axis: int) -> void`: Sets the axis of the remapping source transform.
- `set_reference_range_max(index: int, range_max: float) -> void`: Sets the maximum value of the remapping source range.
- `set_reference_range_min(index: int, range_min: float) -> void`: Sets the minimum value of the remapping source range.
- `set_reference_transform_mode(index: int, transform_mode: int) -> void`: Sets the operation of the remapping source transform.
- `set_relative(index: int, enabled: bool) -> void`: Sets relative option in the setting at `index` to `enabled`.

## Constants

- `TRANSFORM_MODE_POSITION = 0 [TransformMode]`: Convert with position. Transfer the difference.
- `TRANSFORM_MODE_ROTATION = 1 [TransformMode]`: Convert with rotation. The angle is the roll for the specified axis.
- `TRANSFORM_MODE_SCALE = 2 [TransformMode]`: Convert with scale. Transfers the ratio, not the difference.

# VisualShaderNodeIntParameter (Godot 4.8)

Inherits: `VisualShaderNodeParameter`

A visual shader node for shader parameter (uniform) of type `.

## Properties

- `default_value: int = 0`: Default value of this parameter, which will be used if not set externally. `default_value_enabled` must be enabled; defaults to `0` otherwise.
- `default_value_enabled: bool = false`: If `true`, the node will have a custom default value.
- `enum_names: PackedStringArray = PackedStringArray()` *(since 4.4)*: The names used for the enum select in the editor. `hint` must be `HINT_ENUM` for this to take effect.
- `hint: int = 0`: Range hint of this node. Use it to customize valid parameter range.
- `max: int = 100`: The maximum value this parameter can take. `hint` must be either `HINT_RANGE` or `HINT_RANGE_STEP` for this to take effect.
- `min: int = 0`: The minimum value this parameter can take. `hint` must be either `HINT_RANGE` or `HINT_RANGE_STEP` for this to take effect.
- `step: int = 1`: The step between parameter's values. Forces the parameter to be a multiple of the given value. `hint` must be `HINT_RANGE_STEP` for this to take effect.

## Constants

- `HINT_NONE = 0 [Hint]`: The parameter will not constrain its value.
- `HINT_RANGE = 1 [Hint]`: The parameter's value must be within the specified `min`/`max` range.
- `HINT_RANGE_STEP = 2 [Hint]`: The parameter's value must be within the specified range, with the given `step` between values.
- `HINT_ENUM = 3 [Hint]` *(since 4.4)*: The parameter uses an enum to associate preset values to names in the editor.
- `HINT_MAX = 4 [Hint]`: Represents the size of the `Hint` enum.

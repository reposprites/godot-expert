# VisualShaderNodeFloatParameter (Godot 4.8)

Inherits: `VisualShaderNodeParameter`

A scalar float parameter to be used within the visual shader graph.

## Properties

- `default_value: float = 0.0`: A default value to be assigned within the shader.
- `default_value_enabled: bool = false`: Enables usage of the `default_value`.
- `hint: int = 0`: A hint applied to the uniform, which controls the values it can take when set through the Inspector.
- `max: float = 1.0`: Minimum value for range hints. Used if `hint` is set to `HINT_RANGE` or `HINT_RANGE_STEP`.
- `min: float = 0.0`: Maximum value for range hints. Used if `hint` is set to `HINT_RANGE` or `HINT_RANGE_STEP`.
- `step: float = 0.1`: Step (increment) value for the range hint with step. Used if `hint` is set to `HINT_RANGE_STEP`.

## Constants

- `HINT_NONE = 0 [Hint]`: No hint used.
- `HINT_RANGE = 1 [Hint]`: A range hint for scalar value, which limits possible input values between `min` and `max`. Translated to `hint_range(min, max)` in shader code.
- `HINT_RANGE_STEP = 2 [Hint]`: A range hint for scalar value with step, which limits possible input values between `min` and `max`, with a step (increment) of `step`). Translated to `hint_range(min, max, step)` in shader code.
- `HINT_MAX = 3 [Hint]`: Represents the size of the `Hint` enum.

# VisualShaderNodeInput (Godot 4.8)

Inherits: `VisualShaderNode`

Represents the input shader parameter within the visual shader graph.

## Properties

- `input_name: String = "[None]"`: One of the several input constants in lower-case style like: "vertex" (`VERTEX`) or "point_size" (`POINT_SIZE`).

## Methods

- `get_input_real_name() -> String const`: Returns a translated name of the current constant in the Godot Shader Language. E.g. `"ALBEDO"` if the `input_name` equal to `"albedo"`.

## Signals

- `input_type_changed()`: Emitted when input is changed via `input_name`.

# OpenXRAction (Godot 4.8)

Inherits: `Resource`

An OpenXR action.

## Properties

- `action_type: int = 1`: The type of action.
- `localized_name: String = ""`: The localized description of this action.
- `toplevel_paths: PackedStringArray = PackedStringArray()`: A collections of toplevel paths to which this action can be bound.

## Constants

- `OPENXR_ACTION_BOOL = 0 [ActionType]`: This action provides a boolean value.
- `OPENXR_ACTION_FLOAT = 1 [ActionType]`: This action provides a float value between `0.0` and `1.0` for any analog input such as triggers.
- `OPENXR_ACTION_VECTOR2 = 2 [ActionType]`: This action provides a `Vector2` value and can be bound to embedded trackpads and joysticks.
- `OPENXR_ACTION_POSE = 3 [ActionType]`

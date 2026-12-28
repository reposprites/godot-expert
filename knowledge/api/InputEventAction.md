# InputEventAction (Godot 4.8)

Inherits: `InputEvent`

An input event type for actions.

## Properties

- `action: StringName = &""`: The action's name. This is usually the name of an existing action in the `InputMap` which you want this custom event to match.
- `event_index: int = -1` *(since 4.3)*: The real event index in action this event corresponds to (from events defined for this action in the `InputMap`). If `-1`, a unique ID will be used and actions pressed with this ID will need to be released with another `InputEventAction`.
- `pressed: bool = false`: If `true`, the action's state is pressed. If `false`, the action's state is released.
- `strength: float = 1.0`: The action's strength between 0 and 1. This value is considered as equal to 0 if pressed is `false`. The event strength allows faking analog joypad motion events, by specifying how strongly the joypad axis is bent or pressed.

# InputMap (Godot 4.8)

Inherits: `Object`

A singleton that manages all `InputEventAction`s.

## Methods

- `action_add_event(action: StringName, event: InputEvent) -> void`: Adds an `InputEvent` to an action. This `InputEvent` will trigger the action.
- `action_erase_event(action: StringName, event: InputEvent) -> void`: Removes an `InputEvent` from an action.
- `action_erase_events(action: StringName) -> void`: Removes all events from an action.
- `action_get_deadzone(action: StringName) -> float`: Returns a deadzone value for the action.
- `action_get_events(action: StringName) -> InputEvent[]`: Returns an array of `InputEvent`s associated with a given action.
- `action_has_event(action: StringName, event: InputEvent) -> bool`: Returns `true` if the action has the given `InputEvent` associated with it.
- `action_set_deadzone(action: StringName, deadzone: float) -> void`: Sets a deadzone value for the action.
- `add_action(action: StringName, deadzone: float = 0.2) -> void`: Adds an empty action to the `InputMap` with a configurable `deadzone`.
- `erase_action(action: StringName) -> void`: Removes an action from the `InputMap`.
- `event_is_action(event: InputEvent, action: StringName, exact_match: bool = false) -> bool const`: Returns `true` if the given event is part of an existing action. This method ignores keyboard modifiers if the given `InputEvent` is not pressed (for proper release detection). See `action_has_event` if you don't want this behavior.
- `get_action_description(action: StringName) -> String const` *(since 4.5)*: Returns the human-readable description of the given action.
- `get_actions() -> StringName[]`: Returns an array of all actions in the `InputMap`.
- `has_action(action: StringName) -> bool const`: Returns `true` if the `InputMap` has a registered action with the given name.
- `load_from_project_settings() -> void`: Clears all `InputEventAction` in the `InputMap` and load it anew from `ProjectSettings`.

## Signals

- `project_settings_loaded()` *(since 4.6)*: Emitted when the `ProjectSettings` `InputMap` has been loaded.

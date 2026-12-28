# OpenXRActionSet (Godot 4.8)

Inherits: `Resource`

Collection of `OpenXRAction` resources that make up an action set.

## Properties

- `actions: Array = []`: Collection of actions for this action set.
- `localized_name: String = ""`: The localized name of this action set.
- `priority: int = 0`: The priority for this action set.

## Methods

- `add_action(action: OpenXRAction) -> void`: Add an action to this action set.
- `get_action_count() -> int const`: Retrieve the number of actions in our action set.
- `remove_action(action: OpenXRAction) -> void`: Remove an action from this action set.

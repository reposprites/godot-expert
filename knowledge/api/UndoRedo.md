# UndoRedo (Godot 4.8)

Inherits: `Object`

Provides a high-level interface for implementing undo and redo operations.

## Properties

- `max_steps: int = 0` *(since 4.3)*: The maximum number of steps that can be stored in the undo/redo history. If the number of stored steps exceeds this limit, older steps are removed from history and can no longer be reached by calling `undo`. A value of `0` or lower means no limit.

## Methods

- `add_do_method(callable: Callable) -> void`: Register a `Callable` that will be called when the action is committed.
- `add_do_property(object: Object, property: StringName, value: Variant) -> void`: Register a `property` that would change its value to `value` when the action is committed.
- `add_do_reference(object: Object) -> void`: Register a reference to an object that will be erased if the "do" history is deleted. This is useful for objects added by the "do" action and removed by the "undo" action.
- `add_undo_method(callable: Callable) -> void`: Register a `Callable` that will be called when the action is undone.
- `add_undo_property(object: Object, property: StringName, value: Variant) -> void`: Register a `property` that would change its value to `value` when the action is undone.
- `add_undo_reference(object: Object) -> void`: Register a reference to an object that will be erased if the "undo" history is deleted. This is useful for objects added by the "undo" action and removed by the "do" action.
- `clear_history(increase_version: bool = true) -> void`: Clear the undo/redo history and associated references.
- `commit_action(execute: bool = true) -> void`: Commit the action. If `execute` is `true` (which it is by default), all "do" methods/properties are called/set when this function is called.
- `create_action(name: String, merge_mode: int = 0, backward_undo_ops: bool = false) -> void`: Create a new action. After this is called, do all your calls to `add_do_method`, `add_undo_method`, `add_do_property`, and `add_undo_property`, then commit the action with `commit_action`.
- `end_force_keep_in_merge_ends() -> void`: Stops marking operations as to be processed even if the action gets merged with another in the `MERGE_ENDS` mode. See `start_force_keep_in_merge_ends`.
- `get_action_name(id: int) -> String`: Gets the action name from its index.
- `get_current_action() -> int`: Gets the index of the current action.
- `get_current_action_name() -> String const`: Gets the name of the current action, equivalent to `get_action_name(get_current_action())`.
- `get_history_count() -> int`: Returns how many elements are in the history.
- `get_version() -> int const`: Gets the version. Every time a new action is committed, the `UndoRedo`'s version number is increased automatically.
- `has_redo() -> bool const`: Returns `true` if a "redo" action is available.
- `has_undo() -> bool const`: Returns `true` if an "undo" action is available.
- `is_committing_action() -> bool const`: Returns `true` if the `UndoRedo` is currently committing the action, i.e. running its "do" method or property change (see `commit_action`).
- `redo() -> bool`: Redo the last action. Returns `false` if there was no action to redo.
- `start_force_keep_in_merge_ends() -> void`: Marks the next "do" and "undo" operations to be processed even if the action gets merged with another in the `MERGE_ENDS` mode. Return to normal operation using `end_force_keep_in_merge_ends`.
- `undo() -> bool`: Undo the last action. Returns `false` if there was no action to undo.

## Signals

- `version_changed()`: Called when `undo` or `redo` was called.

## Constants

- `MERGE_DISABLE = 0 [MergeMode]`: Makes "do"/"undo" operations stay in separate actions.
- `MERGE_ENDS = 1 [MergeMode]`: Merges this action with the previous one if they have the same name. Keeps only the first action's "undo" operations and the last action's "do" operations. Useful for sequential changes to a single value.
- `MERGE_ALL = 2 [MergeMode]`: Merges this action with the previous one if they have the same name.

# EditorUndoRedoManager (Godot 4.8)

Inherits: `Object`

Manages undo history of scenes opened in the editor.

## Methods

- `add_do_method(object: Object, method: StringName) -> void vararg`: Register a method that will be called when the action is committed (i.e. the "do" action).
- `add_do_property(object: Object, property: StringName, value: Variant) -> void`: Register a property value change for "do".
- `add_do_reference(object: Object) -> void`: Register a reference for "do" that will be erased if the "do" history is lost. This is useful mostly for new nodes created for the "do" call. Do not use for resources.
- `add_undo_method(object: Object, method: StringName) -> void vararg`: Register a method that will be called when the action is undone (i.e. the "undo" action).
- `add_undo_property(object: Object, property: StringName, value: Variant) -> void`: Register a property value change for "undo".
- `add_undo_reference(object: Object) -> void`: Register a reference for "undo" that will be erased if the "undo" history is lost. This is useful mostly for nodes removed with the "do" call (not the "undo" call!).
- `clear_history(id: int = -99, increase_version: bool = true) -> void` *(since 4.4)*: Clears the given undo history. You can clear history for a specific scene, global history, or for all histories at once (except `REMOTE_HISTORY`) if `id` is `INVALID_HISTORY`.
- `commit_action(execute: bool = true) -> void`: Commits the action. If `execute` is `true` (default), all "do" methods/properties are called/set when this function is called.
- `create_action(name: String, merge_mode: int = 0, custom_context: Object = null, backward_undo_ops: bool = false, mark_unsaved: bool = true) -> void`: Create a new action. After this is called, do all your calls to `add_do_method`, `add_undo_method`, `add_do_property`, and `add_undo_property`, then commit the action with `commit_action`.
- `force_fixed_history() -> void` *(since 4.3)*: Forces the next operation (e.g. `add_do_method`) to use the action's history rather than guessing it from the object. This is sometimes needed when a history can't be correctly determined, like for a nested resource that doesn't have a path yet.
- `get_history_undo_redo(id: int) -> UndoRedo const`: Returns the `UndoRedo` object associated with the given history `id`.
- `get_object_history_id(object: Object) -> int const`: Returns the history ID deduced from the given `object`. It can be used with `get_history_undo_redo`.
- `is_committing_action() -> bool const`: Returns `true` if the `EditorUndoRedoManager` is currently committing the action, i.e. running its "do" method or property change (see `commit_action`).

## Signals

- `history_changed()`: Emitted when the list of actions in any history has changed, either when an action is committed or a history is cleared.
- `version_changed()`: Emitted when the version of any history has changed as a result of undo or redo call.

## Constants

- `GLOBAL_HISTORY = 0 [SpecialHistory]`: Global history not associated with any scene, but with external resources etc.
- `REMOTE_HISTORY = -9 [SpecialHistory]`: History associated with remote inspector. Used when live editing a running project.
- `INVALID_HISTORY = -99 [SpecialHistory]`: Invalid "null" history. It's a special value, not associated with any object.

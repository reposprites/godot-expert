# ScriptEditorBase (Godot 4.8)

Inherits: `VBoxContainer`

Base editor for editing scripts in the `ScriptEditor`.

## Methods

- `add_syntax_highlighter(highlighter: EditorSyntaxHighlighter) -> void`: Adds an `EditorSyntaxHighlighter` to the open script.
- `get_base_editor() -> Control const`: Returns the underlying `Control` used for editing scripts. For text scripts, this is a `CodeEdit`.

## Signals

- `edited_script_changed()` **deprecated** This signal should only be used internally.: Emitted after script validation.
- `go_to_help(what: String)` **deprecated** This signal should only be used internally. See `ScriptEditor.goto_help` instead.: Emitted when the user requests a specific documentation page.
- `go_to_method(script: Object, method: String)` **deprecated** This signal should only be used internally.: Emitted when the user requests to view a specific method of a script, similar to `request_open_script_at_line`.
- `name_changed()` **deprecated** This signal should only be used internally.: Emitted after script validation or when the edited resource has changed.
- `replace_in_files_requested(text: String)` **deprecated** This signal should only be used internally.: Emitted when the user request to find and replace text in the file system.
- `request_help(topic: String)` **deprecated** This signal should only be used internally.: Emitted when the user requests contextual help.
- `request_open_script_at_line(script: Object, line: int)` **deprecated** This signal should only be used internally. See `EditorInterface.edit_script` instead.: Emitted when the user requests to view a specific line of a script, similar to `go_to_method`.
- `request_save_history()` **deprecated** This signal should only be used internally.: Emitted when the editor requests to save a new history navigation point.
- `request_save_previous_state(state: Dictionary)` *(since 4.3)* **deprecated** This signal should only be used internally.: Emitted when the editor requests an update to its navigation point.
- `search_in_files_requested(text: String)` **deprecated** This signal should only be used internally.: Emitted when the user request to search text in the file system.

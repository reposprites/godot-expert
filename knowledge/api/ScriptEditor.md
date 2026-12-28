# ScriptEditor (Godot 4.8)

Inherits: `EditorDock`

Godot editor's script editor.

## Methods

- `clear_docs_from_script(script: Script) -> void` *(since 4.5)*: Removes the documentation for the given `script`.
- `close_file(path: String) -> int` *(since 4.7)*: Closes the file at the given `path`, discarding any unsaved changes.
- `get_breakpoints() -> PackedStringArray` *(since 4.4)*: Returns array of breakpoints.
- `get_current_editor() -> ScriptEditorBase const`: Returns the `ScriptEditorBase` object that the user is currently editing.
- `get_current_script() -> Script`: Returns a `Script` that is currently active in editor.
- `get_open_script_editors() -> ScriptEditorBase[] const`: Returns an array with all `ScriptEditorBase` objects which are currently open in editor.
- `get_open_scripts() -> Script[] const`: Returns an array with all `Script` objects which are currently open in editor.
- `get_unsaved_files() -> PackedStringArray const` *(since 4.7)*: Returns an array of file paths of scripts with unsaved changes open in the editor.
- `goto_help(topic: String) -> void` *(since 4.3)*: Opens help for the given topic. The `topic` is an encoded string that controls which class, method, constant, signal, annotation, property, or theme item should be focused.
- `goto_line(line_number: int) -> void`: Goes to the specified line in the current script.
- `open_script_create_dialog(base_name: String, base_path: String) -> void`: Opens the script create dialog. The script will extend `base_name`. The file extension can be omitted from `base_path`. It will be added based on the selected scripting language.
- `register_syntax_highlighter(syntax_highlighter: EditorSyntaxHighlighter) -> void`: Registers the `EditorSyntaxHighlighter` to the editor, the `EditorSyntaxHighlighter` will be available on all open scripts.
- `reload_open_files() -> void` *(since 4.7)*: Reloads all currently opened files. This should be used when opened files are changed outside of the script editor. The user may be prompted to resolve file conflicts, see `EditorSettings.text_editor/behavior/files/auto_reload_scripts_on_external_change`.
- `save_all_scripts() -> void` *(since 4.7)*: Saves all open scripts.
- `unregister_syntax_highlighter(syntax_highlighter: EditorSyntaxHighlighter) -> void`: Unregisters the `EditorSyntaxHighlighter` from the editor.
- `update_docs_from_script(script: Script) -> void` *(since 4.4)*: Updates the documentation for the given `script`.

## Signals

- `editor_script_changed(script: Script)`: Emitted when user changed active script. Argument is a freshly activated `Script`.
- `script_close(script: Script)`: Emitted when editor is about to close the active script. Argument is a `Script` that is going to be closed.

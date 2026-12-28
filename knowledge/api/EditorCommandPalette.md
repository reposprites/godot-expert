# EditorCommandPalette (Godot 4.8)

Inherits: `ConfirmationDialog`

Godot editor's command palette.

## Methods

- `add_command(command_name: String, key_name: String, binded_callable: Callable, shortcut_text: String = "None") -> void`: Adds a custom command to EditorCommandPalette.
- `remove_command(key_name: String) -> void`: Removes the custom command from EditorCommandPalette.

## Removed (do NOT use, old AI training data may still suggest these)

- `dialog_hide_on_ok: bool = false` (last seen in 4.6)

# ScriptCreateDialog (Godot 4.8)

Inherits: `ConfirmationDialog`

Godot editor's popup dialog for creating new `Script` files.

## Properties

- `dialog_hide_on_ok: bool = false`
- `ok_button_text: String = "Create"`
- `title: String = "Attach Node Script"`

## Methods

- `config(inherits: String, path: String, built_in_enabled: bool = true, load_enabled: bool = true) -> void`: Prefills required fields to configure the ScriptCreateDialog for use.

## Signals

- `script_created(script: Script)`: Emitted when the user clicks the OK button.

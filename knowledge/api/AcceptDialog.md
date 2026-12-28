# AcceptDialog (Godot 4.8)

Inherits: `Window`

A base dialog used for user notification.

## Properties

- `dialog_autowrap: bool = false`: Sets autowrapping for the text in the dialog.
- `dialog_close_on_escape: bool = true`: If `true`, the dialog will be hidden when the `ui_close_dialog` action is pressed (by default, this action is bound to `Escape`, or `Cmd + W` on macOS).
- `dialog_hide_on_ok: bool = true`: If `true`, the dialog is hidden when the OK button is pressed. You can set it to `false` if you want to do e.g. input validation when receiving the `confirmed` signal, and handle hiding the dialog in your own logic.
- `dialog_text: String = ""`: The text displayed by the dialog.
- `exclusive: bool = true`
- `keep_title_visible: bool = true` *(since 4.2)*
- `maximize_disabled: bool = true` *(since 4.5)*
- `minimize_disabled: bool = true` *(since 4.5)*
- `ok_button_text: String = ""`: The text displayed by the OK button (see `get_ok_button`). If empty, a default text will be used.
- `transient: bool = true`
- `visible: bool = false`
- `wrap_controls: bool = true`

## Methods

- `add_button(text: String, right: bool = false, action: String = "") -> Button`: Adds a button with label `text` and a custom `action` to the dialog and returns the created button.
- `add_cancel_button(name: String) -> Button`: Adds a button with label `name` and a cancel action to the dialog and returns the created button.
- `get_label() -> Label`: Returns the label used for built-in text.
- `get_ok_button() -> Button`: Returns the OK `Button` instance.
- `register_text_enter(line_edit: LineEdit) -> void`: Registers a `LineEdit` in the dialog. When the enter key is pressed, the dialog will be accepted.
- `remove_button(button: Button) -> void`: Removes the `button` from the dialog. Does NOT free the `button`. The `button` must be a `Button` added with `add_button` or `add_cancel_button` method. After removal, pressing the `button` will no longer emit this dialog's `custom_action` or `canceled` signals.

## Signals

- `canceled()`: Emitted when the dialog is closed or the button created with `add_cancel_button` is pressed.
- `confirmed()`: Emitted when the dialog is accepted, i.e. the OK button is pressed.
- `custom_action(action: StringName)`: Emitted when a custom button with an action is pressed. See `add_button`.

## Removed (do NOT use, old AI training data may still suggest these)

- `title: String = "Alert!"` (last seen in 4.7)

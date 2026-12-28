# InputEventKey (Godot 4.8)

Inherits: `InputEventWithModifiers`

Represents a key on a keyboard being pressed or released.

## Properties

- `echo: bool = false`: If `true`, the key was already pressed before this event. An echo event is a repeated key event sent when the user is holding down the key.
- `key_label: int = 0`: Represents the localized label printed on the key in the current keyboard layout, which corresponds to one of the `Key` constants or any valid Unicode character. Key labels are meant for key prompts.
- `keycode: int = 0`: Latin label printed on the key in the current keyboard layout, which corresponds to one of the `Key` constants. Key codes are meant for shortcuts expressed with a standard Latin keyboard, such as `Ctrl + S` for a "Save" shortcut.
- `location: int = 0` *(since 4.3)*: Represents the location of a key which has both left and right versions, such as `Shift` or `Alt`.
- `physical_keycode: int = 0`: Represents the physical location of a key on the 101/102-key US QWERTY keyboard, which corresponds to one of the `Key` constants. Physical key codes meant for game input, such as WASD movement, where only the location of the keys is important.
- `pressed: bool = false`: If `true`, the key's state is pressed. If `false`, the key's state is released.
- `unicode: int = 0`: The key Unicode character code (when relevant), shifted by modifier keys. Unicode character codes for composite characters and complex scripts may not be available unless IME input mode is active. See `Window.set_ime_active` for more information. Unicode character codes are meant for text input.

## Methods

- `as_text_key_label() -> String const`: Returns a `String` representation of the event's `key_label` and modifiers.
- `as_text_keycode() -> String const`: Returns a `String` representation of the event's `keycode` and modifiers.
- `as_text_location() -> String const` *(since 4.3)*: Returns a `String` representation of the event's `location`. This will be a blank string if the event is not specific to a location.
- `as_text_physical_keycode() -> String const`: Returns a `String` representation of the event's `physical_keycode` and modifiers.
- `get_key_label_with_modifiers() -> int const`: Returns the localized key label combined with modifier keys such as `Shift` or `Alt`. See also `InputEventWithModifiers`.
- `get_keycode_with_modifiers() -> int const`: Returns the Latin keycode combined with modifier keys such as `Shift` or `Alt`. See also `InputEventWithModifiers`.
- `get_physical_keycode_with_modifiers() -> int const`: Returns the physical keycode combined with modifier keys such as `Shift` or `Alt`. See also `InputEventWithModifiers`.

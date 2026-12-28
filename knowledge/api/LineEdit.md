# LineEdit (Godot 4.8)

Inherits: `Control`

An input field for single-line text.

## Properties

- `alignment: int = 0`: The text's horizontal alignment.
- `backspace_deletes_composite_character_enabled: bool = false` *(since 4.5)*: If `true` and `caret_mid_grapheme` is `false`, backspace deletes an entire composite character such as ❤️‍🩹, instead of deleting part of the composite character.
- `caret_blink: bool = false`: If `true`, makes the caret blink.
- `caret_blink_interval: float = 0.65`: The interval at which the caret blinks (in seconds).
- `caret_column: int = 0`: The caret's column position inside the `LineEdit`. When set, the text may scroll to accommodate it.
- `caret_force_displayed: bool = false`: If `true`, the `LineEdit` will always show the caret, even if not editing or focus is lost.
- `caret_mid_grapheme: bool = false`: Allow moving caret, selecting and removing the individual composite character components.
- `clear_button_enabled: bool = false`: If `true`, the `LineEdit` will show a clear button if `text` is not empty, which can be used to clear the text quickly.
- `context_menu_enabled: bool = true`: If `true`, the context menu will appear when right-clicked.
- `deselect_on_focus_loss_enabled: bool = true`: If `true`, the selected text will be deselected when focus is lost.
- `drag_and_drop_selection_enabled: bool = true` *(since 4.2)*: If `true`, allow drag and drop of selected text.
- `draw_control_chars: bool = false`: If `true`, control characters are displayed.
- `editable: bool = true`: If `false`, existing text cannot be modified and new text cannot be added.
- `emoji_menu_enabled: bool = true` *(since 4.4)*: If `true`, "Emoji and Symbols" menu is enabled.
- `expand_to_text_length: bool = false`: If `true`, the `LineEdit` width will increase to stay longer than the `text`. It will `not` compress if the `text` is shortened.
- `flat: bool = false`: If `true`, the `LineEdit` doesn't display decoration.
- `focus_mode: int = 2`
- `icon_expand_mode: int = 0` *(since 4.6)*: Define the scaling behavior of the `right_icon` and the `clear` button.
- `keep_editing_on_text_submit: bool = false` *(since 4.4)*: If `true`, the `LineEdit` will not exit edit mode when text is submitted by pressing `ui_text_submit` action (by default: `Enter` or `Kp Enter`).
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `max_length: int = 0`: Maximum number of characters that can be entered inside the `LineEdit`. If `0`, there is no limit.
- `middle_mouse_paste_enabled: bool = true`: If `false`, using middle mouse button to paste clipboard will be disabled.
- `mouse_default_cursor_shape: int = 1`
- `placeholder_text: String = ""`: Text shown when the `LineEdit` is empty. It is `not` the `LineEdit`'s default value (see `text`).
- `right_icon: Texture2D`: Sets the icon that will appear in the right end of the `LineEdit` if there's no `text`, or always, if `clear_button_enabled` is set to `false`.
- `right_icon_scale: float = 1.0` *(since 4.6)*: Scale ratio of the icon when `icon_expand_mode` is set to `EXPAND_MODE_FIT_TO_LINE_EDIT`.
- `secret: bool = false`: If `true`, every character is replaced with the secret character (see `secret_character`).
- `secret_character: String = "•"`: The character to use to mask secret input. Only a single character can be used as the secret character. If it is longer than one character, only the first one will be used. If it is empty, a space will be used instead.
- `select_all_on_focus: bool = false`: If `true`, the `LineEdit` will select the whole text when it gains focus.
- `selecting_enabled: bool = true`: If `false`, it's impossible to select the text using mouse nor keyboard.
- `shortcut_keys_enabled: bool = true`: If `true`, shortcut keys for context menu items are enabled, even if the context menu is disabled.
- `structured_text_bidi_override: int = 0`: Set BiDi algorithm override for the structured text.
- `structured_text_bidi_override_options: Array = []`: Set additional options for BiDi override.
- `text: String = ""`: String value of the `LineEdit`.
- `text_direction: int = 0`: Base text writing direction.
- `virtual_keyboard_enabled: bool = true`: If `true`, the native virtual keyboard is enabled on platforms that support it.
- `virtual_keyboard_show_on_focus: bool = true` *(since 4.5)*: If `true`, the native virtual keyboard is shown on focus events on platforms that support it.
- `virtual_keyboard_type: int = 0`: Specifies the type of virtual keyboard to show.

## Methods

- `apply_ime() -> void` *(since 4.4)*: Applies text from the `Input Method Editor` (IME) and closes the IME if it is open.
- `cancel_ime() -> void` *(since 4.4)*: Closes the `Input Method Editor` (IME) if it is open. Any text in the IME will be lost.
- `clear() -> void`: Erases the `LineEdit`'s `text`.
- `delete_char_at_caret() -> void`: Deletes one character at the caret's current position (equivalent to pressing `Delete`).
- `delete_text(from_column: int, to_column: int) -> void`: Deletes a section of the `text` going from position `from_column` to `to_column`. Both parameters should be within the text's length.
- `deselect() -> void`: Clears the current selection.
- `edit(hide_focus: bool = false) -> void` *(since 4.4)*: Allows entering edit mode whether the `LineEdit` is focused or not. If `hide_focus` is `true`, the focused state will not be shown (see `Control.grab_focus`).
- `get_menu() -> PopupMenu const`: Returns the `PopupMenu` of this `LineEdit`. By default, this menu is displayed when right-clicking on the `LineEdit`.
- `get_next_composite_character_column(column: int) -> int const` *(since 4.5)*: Returns the correct column at the end of a composite character like ❤️‍🩹 (mending heart; Unicode: `U+2764 U+FE0F U+200D U+1FA79`) which is comprised of more than one Unicode code point, if the caret is at the start of the composite character. Also returns the correct column with the caret at mid grapheme and for non-composite characters.
- `get_previous_composite_character_column(column: int) -> int const` *(since 4.5)*: Returns the correct column at the start of a composite character like ❤️‍🩹 (mending heart; Unicode: `U+2764 U+FE0F U+200D U+1FA79`) which is comprised of more than one Unicode code point, if the caret is at the end of the composite character. Also returns the correct column with the caret at mid grapheme and for non-composite characters.
- `get_scroll_offset() -> float const`: Returns the scroll offset due to `caret_column`, as a number of characters.
- `get_selected_text() -> String` *(since 4.1)*: Returns the text inside the selection.
- `get_selection_from_column() -> int const`: Returns the selection begin column.
- `get_selection_to_column() -> int const`: Returns the selection end column.
- `has_ime_text() -> bool const` *(since 4.4)*: Returns `true` if the user has text in the `Input Method Editor` (IME).
- `has_redo() -> bool const` *(since 4.4)*: Returns `true` if a "redo" action is available.
- `has_selection() -> bool const`: Returns `true` if the user has selected text.
- `has_undo() -> bool const` *(since 4.4)*: Returns `true` if an "undo" action is available.
- `insert_text_at_caret(text: String) -> void`: Inserts `text` at the caret. If the resulting value is longer than `max_length`, nothing happens.
- `is_editing() -> bool const` *(since 4.4)*: Returns whether the `LineEdit` is being edited.
- `is_menu_visible() -> bool const`: Returns whether the menu is visible. Use this instead of `get_menu().visible` to improve performance (so the creation of the menu is avoided).
- `menu_option(option: int) -> void`: Executes a given action as defined in the `MenuItems` enum.
- `select(from: int = 0, to: int = -1) -> void`: Selects characters inside `LineEdit` between `from` and `to`. By default, `from` is at the beginning and `to` at the end.
- `select_all() -> void`: Selects the whole `String`.
- `unedit() -> void` *(since 4.4)*: Allows exiting edit mode while preserving focus.

## Signals

- `editing_toggled(toggled_on: bool)` *(since 4.4)*: Emitted when the `LineEdit` switches in or out of edit mode.
- `text_change_rejected(rejected_substring: String)`: Emitted when appending text that overflows the `max_length`. The appended text is truncated to fit `max_length`, and the part that couldn't fit is passed as the `rejected_substring` argument.
- `text_changed(new_text: String)`: Emitted when the text changes.
- `text_submitted(new_text: String)`: Emitted when the user presses the `ui_text_submit` action (by default: `Enter` or `Kp Enter`) while the `LineEdit` has focus.

## Constants

- `MENU_CUT = 0 [MenuItems]`: Cuts (copies and clears) the selected text.
- `MENU_COPY = 1 [MenuItems]`: Copies the selected text.
- `MENU_PASTE = 2 [MenuItems]`: Pastes the clipboard text over the selected text (or at the caret's position).
- `MENU_CLEAR = 3 [MenuItems]`: Erases the whole `LineEdit` text.
- `MENU_SELECT_ALL = 4 [MenuItems]`: Selects the whole `LineEdit` text.
- `MENU_UNDO = 5 [MenuItems]`: Undoes the previous action.
- `MENU_REDO = 6 [MenuItems]`: Reverse the last undo action.
- `MENU_SUBMENU_TEXT_DIR = 7 [MenuItems]`: ID of "Text Writing Direction" submenu.
- `MENU_DIR_INHERITED = 8 [MenuItems]`: Sets text direction to inherited.
- `MENU_DIR_AUTO = 9 [MenuItems]`: Sets text direction to automatic.
- `MENU_DIR_LTR = 10 [MenuItems]`: Sets text direction to left-to-right.
- `MENU_DIR_RTL = 11 [MenuItems]`: Sets text direction to right-to-left.
- `MENU_DISPLAY_UCC = 12 [MenuItems]`: Toggles control character display.
- `MENU_SUBMENU_INSERT_UCC = 13 [MenuItems]`: ID of "Insert Control Character" submenu.
- `MENU_INSERT_LRM = 14 [MenuItems]`: Inserts left-to-right mark (LRM) character.
- `MENU_INSERT_RLM = 15 [MenuItems]`: Inserts right-to-left mark (RLM) character.
- `MENU_INSERT_LRE = 16 [MenuItems]`: Inserts start of left-to-right embedding (LRE) character.
- `MENU_INSERT_RLE = 17 [MenuItems]`: Inserts start of right-to-left embedding (RLE) character.
- `MENU_INSERT_LRO = 18 [MenuItems]`: Inserts start of left-to-right override (LRO) character.
- `MENU_INSERT_RLO = 19 [MenuItems]`: Inserts start of right-to-left override (RLO) character.
- `MENU_INSERT_PDF = 20 [MenuItems]`: Inserts pop direction formatting (PDF) character.
- `MENU_INSERT_ALM = 21 [MenuItems]`: Inserts Arabic letter mark (ALM) character.
- `MENU_INSERT_LRI = 22 [MenuItems]`: Inserts left-to-right isolate (LRI) character.
- `MENU_INSERT_RLI = 23 [MenuItems]`: Inserts right-to-left isolate (RLI) character.
- `MENU_INSERT_FSI = 24 [MenuItems]`: Inserts first strong isolate (FSI) character.
- `MENU_INSERT_PDI = 25 [MenuItems]`: Inserts pop direction isolate (PDI) character.
- `MENU_INSERT_ZWJ = 26 [MenuItems]`: Inserts zero width joiner (ZWJ) character.
- `MENU_INSERT_ZWNJ = 27 [MenuItems]`: Inserts zero width non-joiner (ZWNJ) character.
- `MENU_INSERT_WJ = 28 [MenuItems]`: Inserts word joiner (WJ) character.
- `MENU_INSERT_SHY = 29 [MenuItems]`: Inserts soft hyphen (SHY) character.
- `MENU_EMOJI_AND_SYMBOL = 30 [MenuItems]` *(since 4.4)*: Opens system emoji and symbol picker.
- `MENU_MAX = 31 [MenuItems]`: Represents the size of the `MenuItems` enum.
- `KEYBOARD_TYPE_DEFAULT = 0 [VirtualKeyboardType]`: Default text virtual keyboard.
- `KEYBOARD_TYPE_MULTILINE = 1 [VirtualKeyboardType]`: Multiline virtual keyboard.
- `KEYBOARD_TYPE_NUMBER = 2 [VirtualKeyboardType]`: Virtual number keypad, useful for PIN entry.
- `KEYBOARD_TYPE_NUMBER_DECIMAL = 3 [VirtualKeyboardType]`: Virtual number keypad, useful for entering fractional numbers.
- `KEYBOARD_TYPE_PHONE = 4 [VirtualKeyboardType]`: Virtual phone number keypad.
- `KEYBOARD_TYPE_EMAIL_ADDRESS = 5 [VirtualKeyboardType]`: Virtual keyboard with additional keys to assist with typing email addresses.
- `KEYBOARD_TYPE_PASSWORD = 6 [VirtualKeyboardType]`: Virtual keyboard for entering a password. On most platforms, this should disable autocomplete and autocapitalization.
- `KEYBOARD_TYPE_URL = 7 [VirtualKeyboardType]`: Virtual keyboard with additional keys to assist with typing URLs.
- `EXPAND_MODE_ORIGINAL_SIZE = 0 [ExpandMode]` *(since 4.6)*: Use the original size for the right icon.
- `EXPAND_MODE_FIT_TO_TEXT = 1 [ExpandMode]` *(since 4.6)*: Scale the right icon's size to match the size of the text.
- `EXPAND_MODE_FIT_TO_LINE_EDIT = 2 [ExpandMode]` *(since 4.6)*: Scale the right icon to fit the LineEdit.

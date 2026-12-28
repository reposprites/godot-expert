# InputEventWithModifiers (Godot 4.8)

Inherits: `InputEventFromWindow`

Abstract base class for input events affected by modifier keys like `Shift` and `Alt`.

## Properties

- `alt_pressed: bool = false`: State of the `Alt` modifier.
- `command_or_control_autoremap: bool = false`: Automatically use `Meta` (`Cmd`) on macOS and `Ctrl` on other platforms. If `true`, `ctrl_pressed` and `meta_pressed` cannot be set.
- `ctrl_pressed: bool = false`: State of the `Ctrl` modifier.
- `device: int = 16` *(since 4.7)*
- `meta_pressed: bool = false`: State of the `Meta` modifier. On Windows and Linux, this represents the Windows key (sometimes called "meta" or "super" on Linux). On macOS, this represents the Command key.
- `shift_pressed: bool = false`: State of the `Shift` modifier.

## Methods

- `get_modifiers_mask() -> int const`: Returns the keycode combination of modifier keys.
- `is_command_or_control_pressed() -> bool const`: On macOS, returns `true` if `Meta` (`Cmd`) is pressed.

# SpinBox (Godot 4.8)

Inherits: `Range`

An input field for numbers.

## Properties

- `alignment: int = 0`: Changes the alignment of the underlying `LineEdit`.
- `custom_arrow_round: bool = false` *(since 4.6)*: If `true`, the value will be rounded to a multiple of `custom_arrow_step` when interacting with the arrow buttons. Otherwise, increments the value by `custom_arrow_step` and then rounds it according to `Range.step`.
- `custom_arrow_step: float = 0.0`: If not `0`, sets the step when interacting with the arrow buttons of the `SpinBox`.
- `editable: bool = true`: If `true`, the `SpinBox` will be editable. Otherwise, it will be read only.
- `format: String = ""` *(since 4.8)*: The formatting of the displayed numeric value, using the same rules as `String`'s `%` operator (see `GDScript format strings`). If empty, the value is displayed with no special formatting. If the format string is invalid, the `SpinBox` will display `"<Invalid>"`, with the error message available as a configuration warning.
- `format_auto_translate_mode: int = 2` *(since 4.8)*: Auto-translation mode for the `format`. Useful when the format has a word that can be translated.
- `plural_format: String` *(since 4.8)*: Plural version of `format`. Used only if `format` is not empty and `format_auto_translate_mode` is not disabled. If either `format` or this contain `%s` the other must also use it. See also `Object.tr_n`.
- `prefix: String = ""` **deprecated** Use `format` instead.: Adds the specified prefix string before the numerical value of the `SpinBox`. This is used only if `format` is empty.
- `select_all_on_focus: bool = false`: If `true`, the `SpinBox` will select the whole text when the `LineEdit` gains focus. Clicking the up and down arrows won't trigger this behavior.
- `size_flags_vertical: int = 1`
- `step: float = 1.0`
- `suffix: String = ""` **deprecated** Use `format` instead.: Adds the specified suffix string after the numerical value of the `SpinBox`. This is used only if `format` is empty.
- `update_on_text_changed: bool = false`: Sets the value of the `Range` for this `SpinBox` when the `LineEdit` text is `changed` instead of `submitted`. See `LineEdit.text_changed` and `LineEdit.text_submitted`.

## Methods

- `apply() -> void`: Applies the current value of this `SpinBox`. This is equivalent to pressing `Enter` while editing the `LineEdit` used by the `SpinBox`. This will cause `LineEdit.text_submitted` to be emitted and its currently contained expression to be evaluated.
- `get_line_edit() -> LineEdit`: Returns the `LineEdit` instance from this `SpinBox`. You can use it to access properties and methods of `LineEdit`.

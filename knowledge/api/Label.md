# Label (Godot 4.8)

Inherits: `Control`

A control for displaying plain text.

## Properties

- `autowrap_mode: int = 0`: If set to something other than `TextServer.AUTOWRAP_OFF`, the text gets wrapped inside the node's bounding rectangle. If you resize the node, it will change its height automatically to show all the text.
- `autowrap_trim_flags: int = 192` *(since 4.5)*: Autowrap space trimming flags. See `TextServer.BREAK_TRIM_START_EDGE_SPACES` and `TextServer.BREAK_TRIM_END_EDGE_SPACES` for more info.
- `clip_text: bool = false`: If `true`, the Label only shows the text that fits inside its bounding rectangle and will clip text horizontally.
- `ellipsis_char: String = "…"` *(since 4.3)*: Ellipsis character used for text clipping.
- `horizontal_alignment: int = 0`: Controls the text's horizontal alignment. Supports left, center, right, and fill (also known as justify).
- `justification_flags: int = 163` *(since 4.1)*: Line fill alignment rules.
- `label_settings: LabelSettings`: A `LabelSettings` resource that can be shared between multiple `Label` nodes. Takes priority over theme properties.
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `lines_skipped: int = 0`: The number of the lines ignored and not displayed from the start of the `text` value.
- `max_lines_visible: int = -1`: Limits the lines of text the node shows on screen.
- `maximum_font_size: int = 60` *(since 4.8)*: The maximum font size used when `resize_font_to_fit` is enabled. If `minimum_font_size` is greater than `maximum_font_size`, the minimum font size takes precedence.
- `minimum_font_size: int = 10` *(since 4.8)*: The minimum font size used when `resize_font_to_fit` is enabled. Also determines the minimum vertical size of this `Label`, potentially used by a parent `Container`. If `minimum_font_size` is greater than `maximum_font_size`, the minimum font size takes precedence.
- `mouse_filter: int = 2`
- `paragraph_separator: String = "\\n"` *(since 4.4)*: String used as a paragraph separator. Each paragraph is processed independently, in its own BiDi context.
- `resize_font_to_fit: bool = false` *(since 4.8)*: If `true`, the text size will automatically shrink or grow to fit within the node's bounding rectangle. It will pick the largest font size between `minimum_font_size` and `maximum_font_size` that doesn't cause the text to be truncated.
- `size_flags_vertical: int = 4`
- `structured_text_bidi_override: int = 0`: Set BiDi algorithm override for the structured text.
- `structured_text_bidi_override_options: Array = []`: Set additional options for BiDi override.
- `tab_stops: PackedFloat32Array = PackedFloat32Array()` *(since 4.1)*: Aligns text to the given tab-stops.
- `text: String = ""`: The text to display on screen.
- `text_direction: int = 0`: Base text writing direction.
- `text_overrun_behavior: int = 0`: The clipping behavior when the text exceeds the node's bounding rectangle.
- `uppercase: bool = false`: If `true`, all the text displays as UPPERCASE.
- `vertical_alignment: int = 0`: Controls the text's vertical alignment. Supports top, center, bottom, and fill.
- `visible_characters: int = -1`: The number of characters to display. If set to `-1`, all characters are displayed. This can be useful when animating the text appearing in a dialog box.
- `visible_characters_behavior: int = 0`: The clipping behavior when `visible_characters` or `visible_ratio` is set.
- `visible_ratio: float = 1.0`: The fraction of characters to display, relative to the total number of characters (see `get_total_character_count`). If set to `1.0`, all characters are displayed. If set to `0.5`, only half of the characters will be displayed. This can be useful when animating the text appearing in a dialog box.

## Methods

- `get_character_bounds(pos: int) -> Rect2 const` *(since 4.3)*: Returns the bounding rectangle of the character at position `pos` in the label's local coordinate system. If the character is a non-visual character or `pos` is outside the valid range, an empty `Rect2` is returned. If the character is a part of a composite grapheme, the bounding rectangle of the whole grapheme is returned.
- `get_line_count() -> int const`: Returns the number of lines of text the Label has.
- `get_line_height(line: int = -1) -> int const`: Returns the height of the line `line`.
- `get_rendered_font_size() -> int const` *(since 4.8)*: Returns the font size that is currently used for rendering. When `resize_font_to_fit` is enabled, this returns the automatically calculated font size. Otherwise, it returns the theme font size.
- `get_total_character_count() -> int const`: Returns the total number of printable characters in the text (excluding spaces and newlines).
- `get_visible_line_count() -> int const`: Returns the number of lines shown. Useful if the `Label`'s height cannot currently display all lines.

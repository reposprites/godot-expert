# Button (Godot 4.8)

Inherits: `BaseButton`

A themed button that can contain text and an icon.

## Properties

- `alignment: int = 1`: Text alignment policy for the button's text.
- `autowrap_mode: int = 0` *(since 4.3)*: If set to something other than `TextServer.AUTOWRAP_OFF`, the text gets wrapped inside the node's bounding rectangle.
- `autowrap_trim_flags: int = 128` *(since 4.5)*: Autowrap space trimming flags. See `TextServer.BREAK_TRIM_START_EDGE_SPACES` and `TextServer.BREAK_TRIM_END_EDGE_SPACES` for more info.
- `clip_text: bool = false`: If `true`, text that is too large to fit the button is clipped horizontally. If `false`, the button will always be wide enough to hold the text. The text is not vertically clipped, and the button's height is not affected by this property.
- `expand_icon: bool = false`: When enabled, the button's icon will expand/shrink to fit the button's size while keeping its aspect. See also `icon_max_width`.
- `flat: bool = false`: Flat buttons don't display decoration.
- `icon: Texture2D`: Button's icon, if text is present the icon will be placed before the text.
- `icon_alignment: int = 0`: Specifies if the icon should be aligned horizontally to the left, right, or center of a button. Uses the same `HorizontalAlignment` constants as the text alignment. If centered horizontally and vertically, text will draw on top of the icon.
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `text: String = ""`: The button's text that will be displayed inside the button's area.
- `text_direction: int = 0`: Base text writing direction.
- `text_overrun_behavior: int = 0`: Sets the clipping behavior when the text exceeds the node's bounding rectangle.
- `vertical_icon_alignment: int = 1` *(since 4.1)*: Specifies if the icon should be aligned vertically to the top, bottom, or center of a button. Uses the same `VerticalAlignment` constants as the text alignment. If centered horizontally and vertically, text will draw on top of the icon.

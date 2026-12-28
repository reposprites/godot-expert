# TextMesh (Godot 4.8)

Inherits: `PrimitiveMesh`

Generate a `PrimitiveMesh` from the text.

## Properties

- `autowrap_mode: int = 0`: If set to something other than `TextServer.AUTOWRAP_OFF`, the text gets wrapped inside the node's bounding rectangle. If you resize the node, it will change its height automatically to show all the text.
- `curve_step: float = 0.5`: Step (in pixels) used to approximate Bézier curves. Lower values result in smoother curves, but is slower to generate and render. Consider adjusting this according to the font size and the typical viewing distance.
- `depth: float = 0.05`: Depths of the mesh, if set to `0.0` only front surface, is generated, and UV layout is changed to use full texture for the front face only.
- `font: Font`: Font configuration used to display text.
- `font_size: int = 16`: Font size of the `TextMesh`'s text. This property works in tandem with `pixel_size`. Higher values will result in a more detailed font, regardless of `curve_step` and `pixel_size`. Consider keeping this value below 63 (inclusive) for good performance, and adjust `pixel_size` as needed to enlarge text.
- `horizontal_alignment: int = 1`: Controls the text's horizontal alignment. Supports left, center, right, and fill (also known as justify).
- `justification_flags: int = 163` *(since 4.1)*: Line fill alignment rules.
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `line_spacing: float = 0.0`: Additional vertical spacing between lines (in pixels), spacing is added to line descent. This value can be negative.
- `offset: Vector2 = Vector2(0, 0)`: The text drawing offset (in pixels).
- `pixel_size: float = 0.01`: The size of one pixel's width on the text to scale it in 3D. This property works in tandem with `font_size`.
- `structured_text_bidi_override: int = 0`: Set BiDi algorithm override for the structured text.
- `structured_text_bidi_override_options: Array = []`: Set additional options for BiDi override.
- `text: String = ""`: The text to generate mesh from.
- `text_direction: int = 0`: Base text writing direction.
- `uppercase: bool = false`: If `true`, all the text displays as UPPERCASE.
- `vertical_alignment: int = 1`: Controls the text's vertical alignment. Supports top, center, and bottom.
- `width: float = 500.0`: Text width (in pixels), used for fill alignment.

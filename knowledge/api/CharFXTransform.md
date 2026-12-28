# CharFXTransform (Godot 4.8)

Inherits: `RefCounted`

Controls how an individual character will be displayed in a `RichTextEffect`.

## Properties

- `color: Color = Color(0, 0, 0, 1)`: The color the character will be drawn with.
- `elapsed_time: float = 0.0`: The time elapsed since the `RichTextLabel` was added to the scene tree (in seconds). Time stops when the `RichTextLabel` is paused (see `Node.process_mode`). Resets when the text in the `RichTextLabel` is changed.
- `env: Dictionary = {}`: Contains the arguments passed in the opening BBCode tag. By default, arguments are strings; if their contents match a type such as `, ` or [float], they will be converted automatically. Color codes in the form `#rrggbb` or `#rgb` will be converted to an opaque `Color`. String arguments may not contain spaces, even if they're quoted. If present, quotes will also be present in the final string.
- `font: RID = RID()`: `TextServer` RID of the font used to render glyph, this value can be used with `TextServer.font_*` methods to retrieve font information.
- `glyph_count: int = 0`: Number of glyphs in the grapheme cluster. This value is set in the first glyph of a cluster.
- `glyph_flags: int = 0`: Glyph flags. See `TextServer.GraphemeFlag` for more info.
- `glyph_index: int = 0`: Glyph index specific to the `font`. If you want to replace this glyph, use `TextServer.font_get_glyph_index` with `font` to get a new glyph index for a single character.
- `offset: Vector2 = Vector2(0, 0)`: The position offset the character will be drawn with (in pixels).
- `outline: bool = false`: If `true`, FX transform is called for outline drawing.
- `range: Vector2i = Vector2i(0, 0)`: Absolute character range in the string, corresponding to the glyph.
- `relative_index: int = 0`: The character offset of the glyph, relative to the current `RichTextEffect` custom block.
- `transform: Transform2D = Transform2D(1, 0, 0, 1, 0, 0)` *(since 4.2)*: The current transform of the current glyph. It can be overridden (for example, by driving the position and rotation from a curve). You can also alter the existing value to apply transforms on top of other effects.
- `visible: bool = true`: If `true`, the character will be drawn. If `false`, the character will be hidden. Characters around hidden characters will reflow to take the space of hidden characters. If this is not desired, set their `color` to `Color(1, 1, 1, 0)` instead.

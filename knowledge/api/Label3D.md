# Label3D (Godot 4.8)

Inherits: `GeometryInstance3D`

A node for displaying plain text in 3D space.

## Properties

- `alpha_antialiasing_edge: float = 0.0`: Threshold at which antialiasing will be applied on the alpha channel.
- `alpha_antialiasing_mode: int = 0`: The type of alpha antialiasing to apply.
- `alpha_cut: int = 0`: The alpha cutting mode to use for the sprite.
- `alpha_hash_scale: float = 1.0`: The hashing scale for Alpha Hash. Recommended values between `0` and `2`.
- `alpha_scissor_threshold: float = 0.5`: Threshold at which the alpha scissor will discard values.
- `autowrap_mode: int = 0`: If set to something other than `TextServer.AUTOWRAP_OFF`, the text gets wrapped inside the node's bounding rectangle. If you resize the node, it will change its height automatically to show all the text.
- `autowrap_trim_flags: int = 192` *(since 4.5)*: Autowrap space trimming flags. See `TextServer.BREAK_TRIM_START_EDGE_SPACES` and `TextServer.BREAK_TRIM_END_EDGE_SPACES` for more info.
- `billboard: int = 0`: The billboard mode to use for the label.
- `cast_shadow: int = 0`
- `double_sided: bool = true`: If `true`, text can be seen from the back as well, if `false`, it is invisible when looking at it from behind.
- `fixed_size: bool = false`: If `true`, the label is rendered at the same size regardless of distance. The label's size on screen is the same as if the camera was `1.0` units away from the label's origin, regardless of the actual distance from the camera. The `Camera3D`'s field of view (or `Camera3D.size` when in orthogonal/frustum mode) still affects the size the label is drawn at.
- `font: Font`: Font configuration used to display text.
- `font_size: int = 32`: Font size of the `Label3D`'s text. To make the font look more detailed when up close, increase `font_size` while decreasing `pixel_size` at the same time.
- `gi_mode: int = 0`
- `horizontal_alignment: int = 1`: Controls the text's horizontal alignment. Supports left, center, right, and fill (also known as justify).
- `justification_flags: int = 163` *(since 4.1)*: Line fill alignment rules.
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `line_spacing: float = 0.0`: Additional vertical spacing between lines (in pixels), spacing is added to line descent. This value can be negative.
- `modulate: Color = Color(1, 1, 1, 1)`: Text `Color` of the `Label3D`.
- `no_depth_test: bool = false`: If `true`, depth testing is disabled and the object will be drawn in render order.
- `offset: Vector2 = Vector2(0, 0)`: The text drawing offset (in pixels).
- `outline_modulate: Color = Color(0, 0, 0, 1)`: The tint of text outline.
- `outline_render_priority: int = -1`: Sets the render priority for the text outline. Higher priority objects will be sorted in front of lower priority objects.
- `outline_size: int = 12`: Text outline size.
- `pixel_size: float = 0.005`: The size of one pixel's width on the label to scale it in 3D. To make the font look more detailed when up close, increase `font_size` while decreasing `pixel_size` at the same time.
- `render_priority: int = 0`: Sets the render priority for the text. Higher priority objects will be sorted in front of lower priority objects.
- `shaded: bool = false`: If `true`, the `Light3D` in the `Environment` has effects on the label.
- `structured_text_bidi_override: int = 0`: Set BiDi algorithm override for the structured text.
- `structured_text_bidi_override_options: Array = []`: Set additional options for BiDi override.
- `text: String = ""`: The text to display on screen.
- `text_direction: int = 0`: Base text writing direction.
- `texture_filter: int = 3`: Filter flags for the texture.
- `uppercase: bool = false`: If `true`, all the text displays as UPPERCASE.
- `vertical_alignment: int = 1`: Controls the text's vertical alignment. Supports top, center, and bottom.
- `width: float = 500.0`: Text width (in pixels), used for autowrap and fill alignment.

## Methods

- `generate_triangle_mesh() -> TriangleMesh const`: Returns a `TriangleMesh` with the label's vertices following its current configuration (such as its `pixel_size`).
- `get_draw_flag(flag: int) -> bool const`: Returns the value of the specified flag.
- `set_draw_flag(flag: int, enabled: bool) -> void`: If `true`, the specified `flag` will be enabled.

## Constants

- `FLAG_SHADED = 0 [DrawFlags]`: If set, lights in the environment affect the label.
- `FLAG_DOUBLE_SIDED = 1 [DrawFlags]`: If set, text can be seen from the back as well. If not, the text is invisible when looking at it from behind.
- `FLAG_DISABLE_DEPTH_TEST = 2 [DrawFlags]`: Disables the depth test, so this object is drawn on top of all others. However, objects drawn after it in the draw order may cover it.
- `FLAG_FIXED_SIZE = 3 [DrawFlags]`: Label is scaled by depth so that it always appears the same size on screen.
- `FLAG_MAX = 4 [DrawFlags]`: Represents the size of the `DrawFlags` enum.
- `ALPHA_CUT_DISABLED = 0 [AlphaCutMode]`: This mode performs standard alpha blending. It can display translucent areas, but transparency sorting issues may be visible when multiple transparent materials are overlapping. `GeometryInstance3D.cast_shadow` has no effect when this transparency mode is used; the `Label3D` will never cast shadows.
- `ALPHA_CUT_DISCARD = 1 [AlphaCutMode]`: This mode only allows fully transparent or fully opaque pixels. Harsh edges will be visible unless some form of screen-space antialiasing is enabled (see `ProjectSettings.rendering/anti_aliasing/quality/screen_space_aa`). This mode is also known as `alpha testing` or `1-bit transparency`.
- `ALPHA_CUT_OPAQUE_PREPASS = 2 [AlphaCutMode]`: This mode draws fully opaque pixels in the depth prepass. This is slower than `ALPHA_CUT_DISABLED` or `ALPHA_CUT_DISCARD`, but it allows displaying translucent areas and smooth edges while using proper sorting.
- `ALPHA_CUT_HASH = 3 [AlphaCutMode]`: This mode draws cuts off all values below a spatially-deterministic threshold, the rest will remain opaque.

# SpriteBase3D (Godot 4.8)

Inherits: `GeometryInstance3D`

2D sprite node in 3D environment.

## Properties

- `alpha_antialiasing_edge: float = 0.0`: Threshold at which antialiasing will be applied on the alpha channel.
- `alpha_antialiasing_mode: int = 0`: The type of alpha antialiasing to apply.
- `alpha_cut: int = 0`: The alpha cutting mode to use for the sprite.
- `alpha_hash_scale: float = 1.0`: The hashing scale for Alpha Hash. Recommended values between `0` and `2`.
- `alpha_scissor_threshold: float = 0.5`: Threshold at which the alpha scissor will discard values.
- `axis: int = 2`: The direction in which the front of the texture faces.
- `billboard: int = 0`: The billboard mode to use for the sprite.
- `centered: bool = true`: If `true`, texture will be centered.
- `double_sided: bool = true`: If `true`, texture can be seen from the back as well, if `false`, it is invisible when looking at it from behind.
- `fixed_size: bool = false`: If `true`, the texture is rendered at the same size regardless of distance. The texture's size on screen is the same as if the camera was `1.0` units away from the texture's origin, regardless of the actual distance from the camera. The `Camera3D`'s field of view (or `Camera3D.size` when in orthogonal/frustum mode) still affects the size the sprite is drawn at.
- `flip_h: bool = false`: If `true`, texture is flipped horizontally.
- `flip_v: bool = false`: If `true`, texture is flipped vertically.
- `modulate: Color = Color(1, 1, 1, 1)`: A color value used to `multiply` the texture's colors. Can be used for mood-coloring or to simulate the color of ambient light.
- `no_depth_test: bool = false`: If `true`, depth testing is disabled and the object will be drawn in render order.
- `offset: Vector2 = Vector2(0, 0)`: The texture's drawing offset.
- `pixel_size: float = 0.01`: The size of one pixel's width on the sprite to scale it in 3D.
- `render_priority: int = 0`: Sets the render priority for the sprite. Higher priority objects will be sorted in front of lower priority objects.
- `shaded: bool = false`: If `true`, the `Light3D` in the `Environment` has effects on the sprite.
- `texture_filter: int = 3`: Filter flags for the texture.
- `transparent: bool = true`: If `true`, the texture's transparency and the opacity are used to make those parts of the sprite invisible.

## Methods

- `generate_triangle_mesh() -> TriangleMesh const`: Returns a `TriangleMesh` with the sprite's vertices following its current configuration (such as its `axis` and `pixel_size`).
- `get_draw_flag(flag: int) -> bool const`: Returns the value of the specified flag.
- `get_item_rect() -> Rect2 const`: Returns the rectangle representing this sprite.
- `set_draw_flag(flag: int, enabled: bool) -> void`: If `true`, the specified flag will be enabled.

## Constants

- `FLAG_TRANSPARENT = 0 [DrawFlags]`: If set, the texture's transparency and the opacity are used to make those parts of the sprite invisible.
- `FLAG_SHADED = 1 [DrawFlags]`: If set, lights in the environment affect the sprite.
- `FLAG_DOUBLE_SIDED = 2 [DrawFlags]`: If set, texture can be seen from the back as well. If not, the texture is invisible when looking at it from behind.
- `FLAG_DISABLE_DEPTH_TEST = 3 [DrawFlags]`: Disables the depth test, so this object is drawn on top of all others. However, objects drawn after it in the draw order may cover it.
- `FLAG_FIXED_SIZE = 4 [DrawFlags]`: Label is scaled by depth so that it always appears the same size on screen.
- `FLAG_MAX = 5 [DrawFlags]`: Represents the size of the `DrawFlags` enum.
- `ALPHA_CUT_DISABLED = 0 [AlphaCutMode]`: This mode performs standard alpha blending. It can display translucent areas, but transparency sorting issues may be visible when multiple transparent materials are overlapping.
- `ALPHA_CUT_DISCARD = 1 [AlphaCutMode]`: This mode only allows fully transparent or fully opaque pixels. Harsh edges will be visible unless some form of screen-space antialiasing is enabled (see `ProjectSettings.rendering/anti_aliasing/quality/screen_space_aa`). On the bright side, this mode doesn't suffer from transparency sorting issues when multiple transparent materials are overlapping. This mode is also known as `alpha testing` or `1-bit transparency`.
- `ALPHA_CUT_OPAQUE_PREPASS = 2 [AlphaCutMode]`: This mode draws fully opaque pixels in the depth prepass. This is slower than `ALPHA_CUT_DISABLED` or `ALPHA_CUT_DISCARD`, but it allows displaying translucent areas and smooth edges while using proper sorting.
- `ALPHA_CUT_HASH = 3 [AlphaCutMode]`: This mode draws cuts off all values below a spatially-deterministic threshold, the rest will remain opaque.

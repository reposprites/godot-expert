# Texture2D (Godot 4.8)

Inherits: `Texture`

Texture for 2D and 3D.

## Methods

- `_draw(to_canvas_item: RID, pos: Vector2, modulate: Color, transpose: bool) -> void virtual const`: Called when the entire `Texture2D` is requested to be drawn over a `CanvasItem`, with the top-left offset specified in `pos`. `modulate` specifies a multiplier for the colors being drawn, while `transpose` specifies whether drawing should be performed in column-major order instead of row-major order (resulting in 90-degree clockwise rotation).
- `_draw_rect(to_canvas_item: RID, rect: Rect2, tile: bool, modulate: Color, transpose: bool) -> void virtual const`: Called when the `Texture2D` is requested to be drawn onto `CanvasItem`'s specified `rect`. `modulate` specifies a multiplier for the colors being drawn, while `transpose` specifies whether drawing should be performed in column-major order instead of row-major order (resulting in 90-degree clockwise rotation).
- `_draw_rect_region(to_canvas_item: RID, rect: Rect2, src_rect: Rect2, modulate: Color, transpose: bool, clip_uv: bool) -> void virtual const`: Called when a part of the `Texture2D` specified by `src_rect`'s coordinates is requested to be drawn onto `CanvasItem`'s specified `rect`. `modulate` specifies a multiplier for the colors being drawn, while `transpose` specifies whether drawing should be performed in column-major order instead of row-major order (resulting in 90-degree clockwise rotation).
- `_get_format() -> int virtual const` *(since 4.7)*: Called when `get_format` is called.
- `_get_height() -> int virtual required const`: Called when the `Texture2D`'s height is queried.
- `_get_image() -> Image virtual const` *(since 4.7)*: Called when `get_image` is called.
- `_get_mipmap_count() -> int virtual const` *(since 4.7)*: Called when `get_mipmap_count` is called.
- `_get_width() -> int virtual required const`: Called when the `Texture2D`'s width is queried.
- `_has_alpha() -> bool virtual const`: Called when the presence of an alpha channel in the `Texture2D` is queried.
- `_has_mipmaps() -> bool virtual const` *(since 4.7)*: Called when `has_mipmaps` is called.
- `_is_pixel_opaque(x: int, y: int) -> bool virtual const`: Called when a pixel's opaque state in the `Texture2D` is queried at the specified `(x, y)` position.
- `create_placeholder() -> Resource const`: Creates a placeholder version of this resource (`PlaceholderTexture2D`).
- `draw(canvas_item: RID, position: Vector2, modulate: Color = Color(1, 1, 1, 1), transpose: bool = false) -> void const`: Draws the texture using a `CanvasItem` with the `RenderingServer` API at the specified `position`.
- `draw_rect(canvas_item: RID, rect: Rect2, tile: bool, modulate: Color = Color(1, 1, 1, 1), transpose: bool = false) -> void const`: Draws the texture using a `CanvasItem` with the `RenderingServer` API.
- `draw_rect_region(canvas_item: RID, rect: Rect2, src_rect: Rect2, modulate: Color = Color(1, 1, 1, 1), transpose: bool = false, clip_uv: bool = true) -> void const`: Draws a part of the texture using a `CanvasItem` with the `RenderingServer` API.
- `get_format() -> int const` *(since 4.7)*: Returns the image format of the texture.
- `get_height() -> int const`: Returns the texture height in pixels.
- `get_image() -> Image const`: Returns an `Image` that is a copy of data from this `Texture2D` (a new `Image` is created each time). `Image`s can be accessed and manipulated directly.
- `get_mipmap_count() -> int const` *(since 4.7)*: Returns the number of mipmaps of the texture.
- `get_size() -> Vector2 const`: Returns the texture size in pixels.
- `get_width() -> int const`: Returns the texture width in pixels.
- `has_alpha() -> bool const`: Returns `true` if this `Texture2D` has an alpha channel.
- `has_mipmaps() -> bool const` *(since 4.7)*: Returns `true` if the texture has mipmaps.

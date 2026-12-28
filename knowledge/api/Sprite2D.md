# Sprite2D (Godot 4.8)

Inherits: `Node2D`

General-purpose sprite node.

## Properties

- `centered: bool = true`: If `true`, texture is centered.
- `flip_h: bool = false`: If `true`, texture is flipped horizontally.
- `flip_v: bool = false`: If `true`, texture is flipped vertically.
- `frame: int = 0`: Current frame to display from sprite sheet. `hframes` or `vframes` must be greater than 1. This property is automatically adjusted when `hframes` or `vframes` are changed to keep pointing to the same visual frame (same column and row). If that's impossible, this value is reset to `0`.
- `frame_coords: Vector2i = Vector2i(0, 0)`: Coordinates of the frame to display from sprite sheet. This is as an alias for the `frame` property. `hframes` or `vframes` must be greater than 1.
- `hframes: int = 1`: The number of columns in the sprite sheet. When this property is changed, `frame` is adjusted so that the same visual frame is maintained (same row and column). If that's impossible, `frame` is reset to `0`.
- `offset: Vector2 = Vector2(0, 0)`: The texture's drawing offset.
- `region_enabled: bool = false`: If `true`, texture is cut from a larger atlas texture. See `region_rect`.
- `region_filter_clip_enabled: bool = false`: If `true`, the area outside of the `region_rect` is clipped to avoid bleeding of the surrounding texture pixels. `region_enabled` must be `true`.
- `region_rect: Rect2 = Rect2(0, 0, 0, 0)`: The region of the atlas texture to display. `region_enabled` must be `true`.
- `texture: Texture2D`: `Texture2D` object to draw.
- `vframes: int = 1`: The number of rows in the sprite sheet. When this property is changed, `frame` is adjusted so that the same visual frame is maintained (same row and column). If that's impossible, `frame` is reset to `0`.

## Methods

- `get_rect() -> Rect2 const`: Returns a `Rect2` representing the Sprite2D's boundary in local coordinates.
- `is_pixel_opaque(pos: Vector2) -> bool const`: Returns `true` if the pixel at the given position is opaque, `false` otherwise. Also returns `false` if the given position is out of bounds or this sprite's `texture` is `null`. `pos` is in local coordinates.

## Signals

- `frame_changed()`: Emitted when the `frame` changes.
- `texture_changed()`: Emitted when the `texture` changes.

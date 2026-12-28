# LabelSettings (Godot 4.8)

Inherits: `Resource`

Provides common settings to customize the text in a `Label`.

## Properties

- `font: Font`: `Font` used for the text.
- `font_color: Color = Color(1, 1, 1, 1)`: Color of the text.
- `font_size: int = 16`: Size of the text.
- `line_spacing: float = 3.0`: Additional vertical spacing between lines (in pixels), spacing is added to line descent. This value can be negative.
- `outline_color: Color = Color(1, 1, 1, 1)`: The color of the outline.
- `outline_size: int = 0`: Text outline size.
- `paragraph_spacing: float = 0.0` *(since 4.4)*: Vertical space between paragraphs. Added on top of `line_spacing`.
- `shadow_color: Color = Color(0, 0, 0, 0)`: Color of the shadow effect. If alpha is `0`, no shadow will be drawn.
- `shadow_offset: Vector2 = Vector2(1, 1)`: Offset of the shadow effect, in pixels.
- `shadow_size: int = 1`: Size of the shadow effect.
- `stacked_outline_count: int = 0` *(since 4.5)*: The number of stacked outlines.
- `stacked_outline_{index}/color: Color = Color(0, 0, 0, 1)` *(since 4.7)*: The color of the outline at `index`.
- `stacked_outline_{index}/size: int = 0` *(since 4.7)*: The size of the outline at `index`.
- `stacked_shadow_count: int = 0` *(since 4.5)*: The number of stacked shadows.
- `stacked_shadow_{index}/color: Color = Color(0, 0, 0, 1)` *(since 4.7)*: The color of the shadow at `index`.
- `stacked_shadow_{index}/offset: Vector2 = Vector2(1, 1)` *(since 4.7)*: The offset of the shadow at `index`.
- `stacked_shadow_{index}/outline_size: int = 0` *(since 4.7)*: The size of the shadow outline at `index`.

## Methods

- `add_stacked_outline(index: int = -1) -> void` *(since 4.5)*: Adds a new stacked outline to the label at the given `index`. If `index` is `-1`, the new stacked outline will be added at the end of the list.
- `add_stacked_shadow(index: int = -1) -> void` *(since 4.5)*: Adds a new stacked shadow to the label at the given `index`. If `index` is `-1`, the new stacked shadow will be added at the end of the list.
- `get_stacked_outline_color(index: int) -> Color const` *(since 4.5)*: Returns the color of the stacked outline at `index`.
- `get_stacked_outline_size(index: int) -> int const` *(since 4.5)*: Returns the size of the stacked outline at `index`.
- `get_stacked_shadow_color(index: int) -> Color const` *(since 4.5)*: Returns the color of the stacked shadow at `index`.
- `get_stacked_shadow_offset(index: int) -> Vector2 const` *(since 4.5)*: Returns the offset of the stacked shadow at `index`.
- `get_stacked_shadow_outline_size(index: int) -> int const` *(since 4.5)*: Returns the outline size of the stacked shadow at `index`.
- `move_stacked_outline(from_index: int, to_position: int) -> void` *(since 4.5)*: Moves the stacked outline at index `from_index` to the given position `to_position` in the array.
- `move_stacked_shadow(from_index: int, to_position: int) -> void` *(since 4.5)*: Moves the stacked shadow at index `from_index` to the given position `to_position` in the array.
- `remove_stacked_outline(index: int) -> void` *(since 4.5)*: Removes the stacked outline at index `index`.
- `remove_stacked_shadow(index: int) -> void` *(since 4.5)*: Removes the stacked shadow at index `index`.
- `set_stacked_outline_color(index: int, color: Color) -> void` *(since 4.5)*: Sets the color of the stacked outline identified by the given `index` to `color`.
- `set_stacked_outline_size(index: int, size: int) -> void` *(since 4.5)*: Sets the size of the stacked outline identified by the given `index` to `size`.
- `set_stacked_shadow_color(index: int, color: Color) -> void` *(since 4.5)*: Sets the color of the stacked shadow identified by the given `index` to `color`.
- `set_stacked_shadow_offset(index: int, offset: Vector2) -> void` *(since 4.5)*: Sets the offset of the stacked shadow identified by the given `index` to `offset`.
- `set_stacked_shadow_outline_size(index: int, size: int) -> void` *(since 4.5)*: Sets the outline size of the stacked shadow identified by the given `index` to `size`.

# StyleBoxFlat (Godot 4.8)

Inherits: `StyleBox`

A customizable `StyleBox` that doesn't use a texture.

## Properties

- `anti_aliasing: bool = true`: Antialiasing draws a small ring around the edges, which fades to transparency. As a result, edges look much smoother. This is only noticeable when using rounded corners or `skew`.
- `anti_aliasing_size: float = 1.0`: This changes the size of the antialiasing effect. `1.0` is recommended for an optimal result at 100% scale, identical to how rounded rectangles are rendered in web browsers and most vector drawing software.
- `bg_color: Color = Color(0.6, 0.6, 0.6, 1)`: The background color of the stylebox.
- `border_blend: bool = false`: If `true`, the border will fade into the background color.
- `border_color: Color = Color(0.8, 0.8, 0.8, 1)`: Sets the color of the border.
- `border_width_bottom: int = 0`: Border width for the bottom border.
- `border_width_left: int = 0`: Border width for the left border.
- `border_width_right: int = 0`: Border width for the right border.
- `border_width_top: int = 0`: Border width for the top border.
- `corner_detail: int = 8`: This sets the number of vertices used for each corner. Higher values result in rounder corners but take more processing power to compute. When choosing a value, you should take the corner radius (`set_corner_radius_all`) into account.
- `corner_radius_bottom_left: int = 0`: The bottom-left corner's radius. If `0`, the corner is not rounded.
- `corner_radius_bottom_right: int = 0`: The bottom-right corner's radius. If `0`, the corner is not rounded.
- `corner_radius_top_left: int = 0`: The top-left corner's radius. If `0`, the corner is not rounded.
- `corner_radius_top_right: int = 0`: The top-right corner's radius. If `0`, the corner is not rounded.
- `draw_center: bool = true`: Toggles drawing of the inner part of the stylebox.
- `expand_margin_bottom: float = 0.0`: Expands the stylebox outside of the control rect on the bottom edge. Useful in combination with `border_width_bottom` to draw a border outside the control rect.
- `expand_margin_left: float = 0.0`: Expands the stylebox outside of the control rect on the left edge. Useful in combination with `border_width_left` to draw a border outside the control rect.
- `expand_margin_right: float = 0.0`: Expands the stylebox outside of the control rect on the right edge. Useful in combination with `border_width_right` to draw a border outside the control rect.
- `expand_margin_top: float = 0.0`: Expands the stylebox outside of the control rect on the top edge. Useful in combination with `border_width_top` to draw a border outside the control rect.
- `shadow_color: Color = Color(0, 0, 0, 0.6)`: The color of the shadow. This has no effect if `shadow_size` is lower than 1.
- `shadow_offset: Vector2 = Vector2(0, 0)`: The shadow offset in pixels. Adjusts the position of the shadow relatively to the stylebox.
- `shadow_size: int = 0`: The shadow size in pixels.
- `skew: Vector2 = Vector2(0, 0)`: If set to a non-zero value on either axis, `skew` distorts the StyleBox horizontally and/or vertically. This can be used for "futuristic"-style UIs. Positive values skew the StyleBox towards the right (X axis) and upwards (Y axis), while negative values skew the StyleBox towards the left (X axis) and downwards (Y axis).

## Methods

- `get_border_width(margin: int) -> int const`: Returns the specified `Side`'s border width.
- `get_border_width_min() -> int const`: Returns the smallest border width out of all four borders.
- `get_corner_radius(corner: int) -> int const`: Returns the given `corner`'s radius.
- `get_expand_margin(margin: int) -> float const`: Returns the size of the specified `Side`'s expand margin.
- `set_border_width(margin: int, width: int) -> void`: Sets the specified `Side`'s border width to `width` pixels.
- `set_border_width_all(width: int) -> void`: Sets the border width to `width` pixels for all sides.
- `set_corner_radius(corner: int, radius: int) -> void`: Sets the corner radius to `radius` pixels for the given `corner`.
- `set_corner_radius_all(radius: int) -> void`: Sets the corner radius to `radius` pixels for all corners.
- `set_expand_margin(margin: int, size: float) -> void`: Sets the expand margin to `size` pixels for the specified `Side`.
- `set_expand_margin_all(size: float) -> void`: Sets the expand margin to `size` pixels for all sides.

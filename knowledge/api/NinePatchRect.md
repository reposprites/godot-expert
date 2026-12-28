# NinePatchRect (Godot 4.8)

Inherits: `Control`

A control that displays a texture by keeping its corners intact, but tiling its edges and center.

## Properties

- `axis_stretch_horizontal: int = 0`: The stretch mode to use for horizontal stretching/tiling.
- `axis_stretch_vertical: int = 0`: The stretch mode to use for vertical stretching/tiling.
- `draw_center: bool = true`: If `true`, draw the panel's center. Else, only draw the 9-slice's borders.
- `mouse_filter: int = 2`
- `patch_margin_bottom: int = 0`: The height of the 9-slice's bottom row. A margin of 16 means the 9-slice's bottom corners and side will have a height of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.
- `patch_margin_left: int = 0`: The width of the 9-slice's left column. A margin of 16 means the 9-slice's left corners and side will have a width of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.
- `patch_margin_right: int = 0`: The width of the 9-slice's right column. A margin of 16 means the 9-slice's right corners and side will have a width of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.
- `patch_margin_top: int = 0`: The height of the 9-slice's top row. A margin of 16 means the 9-slice's top corners and side will have a height of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.
- `region_rect: Rect2 = Rect2(0, 0, 0, 0)`: Rectangular region of the texture to sample from. If you're working with an atlas, use this property to define the area the 9-slice should use. All other properties are relative to this one. If the rect is empty, NinePatchRect will use the whole texture.
- `texture: Texture2D`: The node's texture resource.

## Methods

- `get_patch_margin(margin: int) -> int const`: Returns the size of the margin on the specified `Side`.
- `set_patch_margin(margin: int, value: int) -> void`: Sets the size of the margin on the specified `Side` to `value` pixels.

## Signals

- `texture_changed()`: Emitted when the node's texture changes.

## Constants

- `AXIS_STRETCH_MODE_STRETCH = 0 [AxisStretchMode]`: Stretches the center texture across the NinePatchRect. This may cause the texture to be distorted.
- `AXIS_STRETCH_MODE_TILE = 1 [AxisStretchMode]`: Repeats the center texture across the NinePatchRect. This won't cause any visible distortion. The texture must be seamless for this to work without displaying artifacts between edges.
- `AXIS_STRETCH_MODE_TILE_FIT = 2 [AxisStretchMode]`: Repeats the center texture across the NinePatchRect, but will also stretch the texture to make sure each tile is visible in full. This may cause the texture to be distorted, but less than `AXIS_STRETCH_MODE_STRETCH`. The texture must be seamless for this to work without displaying artifacts between edges.

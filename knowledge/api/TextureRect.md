# TextureRect (Godot 4.8)

Inherits: `Control`

A control that displays a texture.

## Properties

- `expand_mode: int = 0`: Defines how minimum size is determined based on the texture's size.
- `flip_h: bool = false`: If `true`, texture is flipped horizontally.
- `flip_v: bool = false`: If `true`, texture is flipped vertically.
- `mouse_filter: int = 1`
- `stretch_mode: int = 0`: Controls the texture's behavior when resizing the node's bounding rectangle.
- `texture: Texture2D`: The node's `Texture2D` resource.

## Constants

- `EXPAND_KEEP_SIZE = 0 [ExpandMode]`: The minimum size will be equal to texture size, i.e. `TextureRect` can't be smaller than the texture.
- `EXPAND_IGNORE_SIZE = 1 [ExpandMode]`: The size of the texture won't be considered for minimum size calculation, so the `TextureRect` can be shrunk down past the texture size.
- `EXPAND_FIT_WIDTH = 2 [ExpandMode]`: The height of the texture will be ignored. Minimum width will be equal to the current height. Useful for horizontal layouts, e.g. inside `HBoxContainer`.
- `EXPAND_FIT_WIDTH_PROPORTIONAL = 3 [ExpandMode]`: Same as `EXPAND_FIT_WIDTH`, but keeps texture's aspect ratio.
- `EXPAND_FIT_HEIGHT = 4 [ExpandMode]`: The width of the texture will be ignored. Minimum height will be equal to the current width. Useful for vertical layouts, e.g. inside `VBoxContainer`.
- `EXPAND_FIT_HEIGHT_PROPORTIONAL = 5 [ExpandMode]`: Same as `EXPAND_FIT_HEIGHT`, but keeps texture's aspect ratio.
- `STRETCH_SCALE = 0 [StretchMode]`: Scale to fit the node's bounding rectangle.
- `STRETCH_TILE = 1 [StretchMode]`: Tile inside the node's bounding rectangle.
- `STRETCH_KEEP = 2 [StretchMode]`: The texture keeps its original size and stays in the bounding rectangle's top-left corner.
- `STRETCH_KEEP_CENTERED = 3 [StretchMode]`: The texture keeps its original size and stays centered in the node's bounding rectangle.
- `STRETCH_KEEP_ASPECT = 4 [StretchMode]`: Scale the texture to fit the node's bounding rectangle, but maintain the texture's aspect ratio.
- `STRETCH_KEEP_ASPECT_CENTERED = 5 [StretchMode]`: Scale the texture to fit the node's bounding rectangle, center it and maintain its aspect ratio.
- `STRETCH_KEEP_ASPECT_COVERED = 6 [StretchMode]`: Scale the texture so that the shorter side fits the bounding rectangle. The other side clips to the node's limits.

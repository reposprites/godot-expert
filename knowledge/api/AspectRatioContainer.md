# AspectRatioContainer (Godot 4.8)

Inherits: `Container`

A container that preserves the proportions of its child controls.

## Properties

- `alignment_horizontal: int = 1`: Specifies the horizontal relative position of child controls.
- `alignment_vertical: int = 1`: Specifies the vertical relative position of child controls.
- `ratio: float = 1.0`: The aspect ratio to enforce on child controls. This is the width divided by the height. The ratio depends on the `stretch_mode`.
- `stretch_mode: int = 2`: The stretch mode used to align child controls.

## Constants

- `STRETCH_WIDTH_CONTROLS_HEIGHT = 0 [StretchMode]`: The height of child controls is automatically adjusted based on the width of the container.
- `STRETCH_HEIGHT_CONTROLS_WIDTH = 1 [StretchMode]`: The width of child controls is automatically adjusted based on the height of the container.
- `STRETCH_FIT = 2 [StretchMode]`: The bounding rectangle of child controls is automatically adjusted to fit inside the container while keeping the aspect ratio.
- `STRETCH_COVER = 3 [StretchMode]`: The width and height of child controls is automatically adjusted to make their bounding rectangle cover the entire area of the container while keeping the aspect ratio.
- `ALIGNMENT_BEGIN = 0 [AlignmentMode]`: Aligns child controls with the beginning (left or top) of the container.
- `ALIGNMENT_CENTER = 1 [AlignmentMode]`: Aligns child controls with the center of the container.
- `ALIGNMENT_END = 2 [AlignmentMode]`: Aligns child controls with the end (right or bottom) of the container.

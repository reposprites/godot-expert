# FlowContainer (Godot 4.8)

Inherits: `Container`

A container that arranges its child controls horizontally or vertically and wraps them around at the borders.

## Properties

- `alignment: int = 0`: The alignment of the container's children (must be one of `ALIGNMENT_BEGIN`, `ALIGNMENT_CENTER`, or `ALIGNMENT_END`).
- `last_wrap_alignment: int = 0` *(since 4.3)*: The wrap behavior of the last, partially filled row or column (must be one of `LAST_WRAP_ALIGNMENT_INHERIT`, `LAST_WRAP_ALIGNMENT_BEGIN`, `LAST_WRAP_ALIGNMENT_CENTER`, or `LAST_WRAP_ALIGNMENT_END`).
- `reverse_fill: bool = false` *(since 4.3)*: If `true`, reverses fill direction. Horizontal `FlowContainer`s will fill rows bottom to top, vertical `FlowContainer`s will fill columns right to left.
- `vertical: bool = false`: If `true`, the `FlowContainer` will arrange its children vertically, rather than horizontally.

## Methods

- `get_line_count() -> int const`: Returns the current line count.

## Constants

- `ALIGNMENT_BEGIN = 0 [AlignmentMode]`: The child controls will be arranged at the beginning of the container, i.e. top if orientation is vertical, left if orientation is horizontal (right for RTL layout).
- `ALIGNMENT_CENTER = 1 [AlignmentMode]`: The child controls will be centered in the container.
- `ALIGNMENT_END = 2 [AlignmentMode]`: The child controls will be arranged at the end of the container, i.e. bottom if orientation is vertical, right if orientation is horizontal (left for RTL layout).
- `LAST_WRAP_ALIGNMENT_INHERIT = 0 [LastWrapAlignmentMode]` *(since 4.3)*: The last partially filled row or column will wrap aligned to the previous row or column in accordance with `alignment`.
- `LAST_WRAP_ALIGNMENT_BEGIN = 1 [LastWrapAlignmentMode]` *(since 4.3)*: The last partially filled row or column will wrap aligned to the beginning of the previous row or column.
- `LAST_WRAP_ALIGNMENT_CENTER = 2 [LastWrapAlignmentMode]` *(since 4.3)*: The last partially filled row or column will wrap aligned to the center of the previous row or column.
- `LAST_WRAP_ALIGNMENT_END = 3 [LastWrapAlignmentMode]` *(since 4.3)*: The last partially filled row or column will wrap aligned to the end of the previous row or column.

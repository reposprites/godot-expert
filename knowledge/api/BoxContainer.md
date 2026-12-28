# BoxContainer (Godot 4.8)

Inherits: `Container`

A container that arranges its child controls horizontally or vertically.

## Properties

- `alignment: int = 0`: The alignment of the container's children (must be one of `ALIGNMENT_BEGIN`, `ALIGNMENT_CENTER`, or `ALIGNMENT_END`).
- `reverse_sort: bool = false` *(since 4.8)*: If `true`, the `BoxContainer` will arrange its children in reverse order.
- `vertical: bool = false`: If `true`, the `BoxContainer` will arrange its children vertically, rather than horizontally.

## Methods

- `add_spacer(begin: bool) -> Control`: Adds a `Control` node to the box as a spacer. If `begin` is `true`, it will insert the `Control` node in front of all other children.

## Constants

- `ALIGNMENT_BEGIN = 0 [AlignmentMode]`: The child controls will be arranged at the beginning of the container, i.e. top if orientation is vertical, left if orientation is horizontal (right for RTL layout).
- `ALIGNMENT_CENTER = 1 [AlignmentMode]`: The child controls will be centered in the container.
- `ALIGNMENT_END = 2 [AlignmentMode]`: The child controls will be arranged at the end of the container, i.e. bottom if orientation is vertical, right if orientation is horizontal (left for RTL layout).

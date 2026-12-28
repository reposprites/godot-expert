# VisibleOnScreenNotifier2D (Godot 4.8)

Inherits: `Node2D`

A rectangular region of 2D space that detects whether it is visible on screen.

## Properties

- `rect: Rect2 = Rect2(-10, -10, 20, 20)`: The VisibleOnScreenNotifier2D's bounding rectangle.
- `show_rect: bool = true` *(since 4.5)*: If `true`, shows the rectangle area of `rect` in the editor with a translucent magenta fill. Unlike changing the visibility of the VisibleOnScreenNotifier2D, this does not affect the screen culling detection.

## Methods

- `is_on_screen() -> bool const`: If `true`, the bounding rectangle is on the screen.

## Signals

- `screen_entered()`: Emitted when the VisibleOnScreenNotifier2D enters the screen.
- `screen_exited()`: Emitted when the VisibleOnScreenNotifier2D exits the screen.

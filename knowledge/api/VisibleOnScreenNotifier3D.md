# VisibleOnScreenNotifier3D (Godot 4.8)

Inherits: `VisualInstance3D`

A box-shaped region of 3D space that detects whether it is visible on screen.

## Properties

- `aabb: AABB = AABB(-1, -1, -1, 2, 2, 2)`: The `VisibleOnScreenNotifier3D`'s bounding box.

## Methods

- `is_on_screen() -> bool const`: Returns `true` if the bounding box is on the screen.

## Signals

- `screen_entered()`: Emitted when the `VisibleOnScreenNotifier3D` enters the screen.
- `screen_exited()`: Emitted when the `VisibleOnScreenNotifier3D` exits the screen.

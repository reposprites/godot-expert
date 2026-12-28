# InputEventGesture (Godot 4.8)

Inherits: `InputEventWithModifiers`

Abstract base class for touch gestures.

## Properties

- `device: int = 0` *(since 4.7)*
- `position: Vector2 = Vector2(0, 0)`: The local gesture position relative to the `Viewport`. If used in `Control._gui_input`, the position is relative to the current `Control` that received this gesture.

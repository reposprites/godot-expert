# TouchScreenButton (Godot 4.8)

Inherits: `Node2D`

Button for touch screen devices for gameplay use.

## Properties

- `action: String = ""`: The button's action. Actions can be handled with `InputEventAction`.
- `bitmask: BitMap`: The button's bitmask.
- `passby_press: bool = false`: If `true`, the `pressed` and `released` signals are emitted whenever a pressed finger goes in and out of the button, even if the pressure started outside the active area of the button.
- `shape: Shape2D`: The button's shape.
- `shape_centered: bool = true`: If `true`, the button's shape is centered in the provided texture. If no texture is used, this property has no effect.
- `shape_visible: bool = true`: If `true`, the button's shape is visible in the editor.
- `texture_normal: Texture2D`: The button's texture for the normal state.
- `texture_pressed: Texture2D`: The button's texture for the pressed state.
- `visibility_mode: int = 0`: The button's visibility mode.

## Methods

- `is_pressed() -> bool const`: Returns `true` if this button is currently pressed.

## Signals

- `pressed()`: Emitted when the button is pressed (down).
- `released()`: Emitted when the button is released (up).

## Constants

- `VISIBILITY_ALWAYS = 0 [VisibilityMode]`: Always visible.
- `VISIBILITY_TOUCHSCREEN_ONLY = 1 [VisibilityMode]`: Visible on touch screens only.

# StatusIndicator (Godot 4.8)

Inherits: `Node`
New in 4.3

Application status indicator (also known as notification area icon, or tray icon).

## Properties

- `icon: Texture2D`: Status indicator icon.
- `menu: NodePath = NodePath("")`: Status indicator native popup menu. If this is set, the `pressed` signal is not emitted.
- `tooltip: String = ""`: Status indicator tooltip.
- `visible: bool = true`: If `true`, the status indicator is visible.

## Methods

- `get_rect() -> Rect2 const`: Returns the status indicator rectangle in screen coordinates. If this status indicator is not visible, returns an empty `Rect2`.

## Signals

- `pressed(mouse_button: int, mouse_position: Vector2i)`: Emitted when the status indicator is pressed.

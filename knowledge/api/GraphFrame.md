# GraphFrame (Godot 4.8)

Inherits: `GraphElement`
New in 4.3

GraphFrame is a special `GraphElement` that can be used to organize other `GraphElement`s inside a `GraphEdit`.

## Properties

- `autoshrink_enabled: bool = true`: If `true`, the frame's rect will be adjusted automatically to enclose all attached `GraphElement`s.
- `autoshrink_margin: int = 40`: The margin around the attached nodes that is used to calculate the size of the frame when `autoshrink_enabled` is `true`.
- `drag_margin: int = 16`: The margin inside the frame that can be used to drag the frame.
- `mouse_filter: int = 0`
- `tint_color: Color = Color(0.3, 0.3, 0.3, 0.75)`: The color of the frame when `tint_color_enabled` is `true`.
- `tint_color_enabled: bool = false`: If `true`, the tint color will be used to tint the frame.
- `title: String = ""`: Title of the frame.

## Methods

- `get_titlebar_hbox() -> HBoxContainer`: Returns the `HBoxContainer` used for the title bar, only containing a `Label` for displaying the title by default.

## Signals

- `autoshrink_changed()`: Emitted when `autoshrink_enabled` or `autoshrink_margin` changes.

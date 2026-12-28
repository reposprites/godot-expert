# Path3D (Godot 4.8)

Inherits: `Node3D`

Contains a `Curve3D` path for `PathFollow3D` nodes to follow.

## Properties

- `curve: Curve3D`: A `Curve3D` describing the path.
- `debug_custom_color: Color = Color(0, 0, 0, 1)` *(since 4.5)*: The custom color used to draw the path in the editor. If set to `Color.BLACK` (as by default), the color set in `ProjectSettings.debug/shapes/paths/geometry_color` is used.

## Signals

- `curve_changed()`: Emitted when the `curve` changes.
- `debug_color_changed()` *(since 4.5)*: Emitted when the `debug_custom_color` changes.

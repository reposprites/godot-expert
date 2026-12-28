# GraphElement (Godot 4.8)

Inherits: `Container`
New in 4.2

A container that represents a basic element that can be placed inside a `GraphEdit` control.

## Properties

- `draggable: bool = true`: If `true`, the user can drag the GraphElement.
- `position_offset: Vector2 = Vector2(0, 0)`: The offset of the GraphElement, relative to the scroll offset of the `GraphEdit`.
- `resizable: bool = false`: If `true`, the user can resize the GraphElement.
- `scaling_menus: bool = false` *(since 4.6)*: If `true`, `PopupMenu`s that are descendants of the GraphElement are scaled with the `GraphEdit` zoom.
- `selectable: bool = true`: If `true`, the user can select the GraphElement.
- `selected: bool = false`: If `true`, the GraphElement is selected.

## Signals

- `delete_request()`: Emitted when removing the GraphElement is requested.
- `dragged(from: Vector2, to: Vector2)`: Emitted when the GraphElement is dragged.
- `node_deselected()`: Emitted when the GraphElement is deselected.
- `node_selected()`: Emitted when the GraphElement is selected.
- `position_offset_changed()`: Emitted when the GraphElement is moved.
- `raise_request()`: Emitted when displaying the GraphElement over other ones is requested. Happens on focusing (clicking into) the GraphElement.
- `resize_end(new_size: Vector2)` *(since 4.3)*: Emitted when releasing the mouse button after dragging the resizer handle (see `resizable`).
- `resize_request(new_size: Vector2)`: Emitted when resizing the GraphElement is requested. Happens on dragging the resizer handle (see `resizable`).

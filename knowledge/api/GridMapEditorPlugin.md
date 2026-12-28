# GridMapEditorPlugin (Godot 4.8)

Inherits: `EditorPlugin`
New in 4.4

Editor for `GridMap` nodes.

## Methods

- `clear_selection() -> void`: Deselects any currently selected cells.
- `get_current_grid_map() -> GridMap const`: Returns the `GridMap` node currently edited by the grid map editor.
- `get_selected_cells() -> Array const`: Returns an array of `Vector3i`s with the selected cells' coordinates.
- `get_selected_palette_item() -> int const`: Returns the index of the selected `MeshLibrary` item in the grid map editor's palette or `-1` if no item is selected.
- `get_selection() -> AABB const`: Returns the cell coordinate bounds of the current selection. Use `has_selection` to check if there is an active selection.
- `has_selection() -> bool const`: Returns `true` if there are selected cells.
- `set_selected_palette_item(item: int) -> void const`: Selects the `MeshLibrary` item with the given index in the grid map editor's palette. If a negative index is given, no item will be selected. If a value greater than the last index is given, the last item will be selected.
- `set_selection(begin: Vector3i, end: Vector3i) -> void`: Selects the cells inside the given bounds from `begin` to `end`.

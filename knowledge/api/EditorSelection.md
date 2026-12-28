# EditorSelection (Godot 4.8)

Inherits: `Object`

Manages the SceneTree selection in the editor.

## Methods

- `add_node(node: Node) -> void`: Adds a node to the selection.
- `clear() -> void`: Clear the selection.
- `get_selected_nodes() -> Node[]`: Returns the list of selected nodes.
- `get_top_selected_nodes() -> Node[]` *(since 4.5)*: Returns the list of top selected nodes only, excluding any children. This is useful for performing transform operations (moving them, rotating, etc.).
- `get_transformable_selected_nodes() -> Node[]` **deprecated** Use `get_top_selected_nodes` instead.: Returns the list of top selected nodes only, excluding any children. This is useful for performing transform operations (moving them, rotating, etc.). See `get_top_selected_nodes`.
- `remove_node(node: Node) -> void`: Removes a node from the selection.

## Signals

- `selection_changed()`: Emitted when the selection changes.

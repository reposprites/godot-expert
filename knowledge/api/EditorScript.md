# EditorScript (Godot 4.8)

Inherits: `RefCounted`

Base script that can be used to add extension functions to the editor.

## Methods

- `_run() -> void virtual required`: This method is executed by the Editor when `File > Run` is used.
- `add_root_node(node: Node) -> void` **deprecated** Use `EditorInterface.add_root_node` instead.: Makes `node` root of the currently opened scene. Only works if the scene is empty. If the `node` is a scene instance, an inheriting scene will be created.
- `get_editor_interface() -> EditorInterface const` **deprecated** `EditorInterface` is a global singleton and can be accessed directly by its name.: Returns the `EditorInterface` singleton instance.
- `get_scene() -> Node const` **deprecated** Use `EditorInterface.get_edited_scene_root` instead.: Returns the edited (current) scene's root `Node`. Equivalent of `EditorInterface.get_edited_scene_root`.

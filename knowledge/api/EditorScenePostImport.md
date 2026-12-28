# EditorScenePostImport (Godot 4.8)

Inherits: `RefCounted`

Post-processes scenes after import.

## Methods

- `_post_import(scene: Node) -> Object virtual`: Called after the scene was imported. This method must return the modified version of the scene.
- `get_source_file() -> String const`: Returns the source file path which got imported (e.g. `res://scene.dae`).

# EditorScenePostImportPlugin (Godot 4.8)

Inherits: `RefCounted`

Plugin to control and modifying the process of importing a scene.

## Methods

- `_get_import_options(path: String) -> void virtual`: Override to add general import options. These will appear in the main import dock on the editor. Add options via `add_import_option` and `add_import_option_advanced`.
- `_get_internal_import_options(category: int) -> void virtual`: Override to add internal import options. These will appear in the 3D scene import dialog. Add options via `add_import_option` and `add_import_option_advanced`.
- `_get_internal_option_update_view_required(category: int, option: String) -> Variant virtual const`: Should return `true` if the 3D view of the import dialog needs to update when changing the given option.
- `_get_internal_option_visibility(category: int, for_animation: bool, option: String) -> Variant virtual const`: Should return `true` to show the given option, `false` to hide the given option, or `null` to ignore.
- `_get_option_visibility(path: String, for_animation: bool, option: String) -> Variant virtual const`: Should return `true` to show the given option, `false` to hide the given option, or `null` to ignore.
- `_internal_process(category: int, base_node: Node, node: Node, resource: Resource) -> void virtual`: Process a specific node or resource for a given category.
- `_post_process(scene: Node) -> void virtual`: Post-process the scene. This function is called after the final scene has been configured.
- `_pre_process(scene: Node) -> void virtual`: Pre-process the scene. This function is called right after the scene format loader loaded the scene and no changes have been made.
- `add_import_option(name: String, value: Variant) -> void`: Add a specific import option (name and default value only). This function can only be called from `_get_import_options` and `_get_internal_import_options`.
- `add_import_option_advanced(type: int, name: String, default_value: Variant, hint: int = 0, hint_string: String = "", usage_flags: int = 6) -> void`: Add a specific import option. This function can only be called from `_get_import_options` and `_get_internal_import_options`.
- `get_option_value(name: StringName) -> Variant const`: Query the value of an option. This function can only be called from those querying visibility, or processing.

## Constants

- `INTERNAL_IMPORT_CATEGORY_NODE = 0 [InternalImportCategory]`
- `INTERNAL_IMPORT_CATEGORY_MESH_3D_NODE = 1 [InternalImportCategory]`
- `INTERNAL_IMPORT_CATEGORY_MESH = 2 [InternalImportCategory]`
- `INTERNAL_IMPORT_CATEGORY_MATERIAL = 3 [InternalImportCategory]`
- `INTERNAL_IMPORT_CATEGORY_ANIMATION = 4 [InternalImportCategory]`
- `INTERNAL_IMPORT_CATEGORY_ANIMATION_NODE = 5 [InternalImportCategory]`
- `INTERNAL_IMPORT_CATEGORY_SKELETON_3D_NODE = 6 [InternalImportCategory]`
- `INTERNAL_IMPORT_CATEGORY_MAX = 7 [InternalImportCategory]`

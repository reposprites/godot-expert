# EditorSceneFormatImporter (Godot 4.8)

Inherits: `RefCounted`

Imports scenes from third-parties' 3D files.

## Methods

- `_get_extensions() -> PackedStringArray virtual required const`: Return supported file extensions for this scene importer.
- `_get_import_options(path: String) -> void virtual`: Override to add general import options. These will appear in the main import dock on the editor. Add options via `add_import_option` and `add_import_option_advanced`.
- `_get_option_visibility(path: String, for_animation: bool, option: String) -> Variant virtual const`: Should return `true` to show the given option, `false` to hide the given option, or `null` to ignore.
- `_import_scene(path: String, flags: int, options: Dictionary) -> Object virtual required`: Perform the bulk of the scene import logic here, for example using `GLTFDocument` or `FBXDocument`.
- `add_import_option(name: String, value: Variant) -> void` *(since 4.4)*: Add a specific import option (name and default value only). This function can only be called from `_get_import_options`.
- `add_import_option_advanced(type: int, name: String, default_value: Variant, hint: int = 0, hint_string: String = "", usage_flags: int = 6) -> void` *(since 4.4)*: Add a specific import option. This function can only be called from `_get_import_options`.

## Constants

- `IMPORT_SCENE = 1 [ImportFlags]`: Unused flag (this has no effect when enabled).
- `IMPORT_ANIMATION = 2 [ImportFlags]`: Import animations from the 3D scene. When importing a scene as an `AnimationLibrary`, this flag is always enabled.
- `IMPORT_FAIL_ON_MISSING_DEPENDENCIES = 4 [ImportFlags]`: Unused flag (this has no effect when enabled).
- `IMPORT_GENERATE_TANGENT_ARRAYS = 8 [ImportFlags]`: If `true`, generate vertex tangents using `Mikktspace` if the input meshes don't have tangent data. When possible, it's recommended to let the 3D modeling software generate tangents on export instead of relying on this option. Tangents are required for correct display of normal and height maps, along with any material/shader features that require tangents.
- `IMPORT_USE_NAMED_SKIN_BINDS = 16 [ImportFlags]`: If checked, use named `Skin`s for animation. The `MeshInstance3D` node contains 3 properties of relevance here: a skeleton `NodePath` pointing to the `Skeleton3D` node (usually `..`), a mesh, and a skin:
- `IMPORT_DISCARD_MESHES_AND_MATERIALS = 32 [ImportFlags]`: Ignore meshes and materials on import. When importing a scene as an `AnimationLibrary`, this flag is always enabled.
- `IMPORT_FORCE_DISABLE_MESH_COMPRESSION = 64 [ImportFlags]` *(since 4.2)*: If `true`, mesh compression will not be used. Consider enabling if you notice blocky artifacts in your mesh normals or UVs, or if you have meshes that are larger than a few thousand meters in each direction.

## Removed (do NOT use, old AI training data may still suggest these)

- `_get_import_flags() -> int virtual const` (last seen in 4.3)

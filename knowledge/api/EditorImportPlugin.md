# EditorImportPlugin (Godot 4.8)

Inherits: `ResourceImporter`

Registers a custom resource importer in the editor. Use the class to parse any file and import it as a new resource type.

## Methods

- `_can_import_threaded() -> bool virtual const` *(since 4.3)*: Tells whether this importer can be run in parallel on threads, or, on the contrary, it's only safe for the editor to call it from the main thread, for one file at a time.
- `_get_format_version() -> int virtual const` *(since 4.4)*: Gets the format version of this importer. Increment this version when making incompatible changes to the format of the imported resources.
- `_get_import_options(path: String, preset_index: int) -> Dictionary[] virtual required const`: Gets the options and default values for the preset at this index. Returns an Array of Dictionaries with the following keys: `name`, `default_value`, `property_hint` (optional), `hint_string` (optional), `usage` (optional).
- `_get_import_order() -> int virtual const`: Gets the order of this importer to be run when importing resources. Importers with `lower` import orders will be called first, and higher values will be called later. Use this to ensure the importer runs after the dependencies are already imported. The default import order is `0` unless overridden by a specific importer. See `ResourceImporter.ImportOrder` for some predefined values.
- `_get_importer_name() -> String virtual required const`: Gets the unique name of the importer.
- `_get_option_visibility(path: String, option_name: StringName, options: Dictionary) -> bool virtual const`: Gets whether the import option specified by `option_name` should be visible in the Import dock. The default implementation always returns `true`, making all options visible. This is mainly useful for hiding options that depend on others if one of them is disabled.
- `_get_preset_count() -> int virtual const`: Gets the number of initial presets defined by the plugin. Use `_get_import_options` to get the default options for the preset and `_get_preset_name` to get the name of the preset.
- `_get_preset_name(preset_index: int) -> String virtual required const`: Gets the name of the options preset at this index.
- `_get_priority() -> float virtual const`: Gets the priority of this plugin for the recognized extension. Higher priority plugins will be preferred. The default priority is `1.0`.
- `_get_recognized_extensions() -> PackedStringArray virtual required const`: Gets the list of file extensions to associate with this loader (case-insensitive). e.g. `["obj"]`.
- `_get_resource_type() -> String virtual required const`: Gets the Godot resource type associated with this loader. e.g. `"Mesh"` or `"Animation"`.
- `_get_save_extension() -> String virtual required const`: Gets the extension used to save this resource in the `.godot/imported` directory (see `ProjectSettings.application/config/use_hidden_project_data_directory`).
- `_get_visible_name() -> String virtual required const`: Gets the name to display in the import window. You should choose this name as a continuation to "Import as", e.g. "Import as Special Mesh".
- `_import(source_file: String, save_path: String, options: Dictionary, platform_variants: String[], gen_files: String[]) -> int virtual required const`: Imports `source_file` with the specified import `options`. Should return `@GlobalScope.OK` if the import is successful.
- `append_import_external_resource(path: String, custom_options: Dictionary = {}, custom_importer: String = "", generator_parameters: Variant = null) -> int`: This function can only be called during the `_import` callback and it allows manually importing resources from it. This is useful when the imported file generates external resources that require importing (as example, images). Custom parameters for the ".import" file can be passed via the `custom_options`. Additionally, in cases where multiple importers can handle a file, the `custom_importer` can be specified to force a specific one. This function performs a resource import and returns immediately with a success or error code. `generator_parameters` defines optional extra metadata which will be stored as `generator_parameters` in the `remap` section of the `.import` file, for example to store a md5 hash of the source data.

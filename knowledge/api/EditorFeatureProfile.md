# EditorFeatureProfile (Godot 4.8)

Inherits: `RefCounted`

An editor feature profile which can be used to disable specific features.

## Methods

- `get_feature_name(feature: int) -> String`: Returns the specified `feature`'s human-readable name.
- `is_class_disabled(class_name: StringName) -> bool const`: Returns `true` if the class specified by `class_name` is disabled. When disabled, the class won't appear in the Create New Node dialog.
- `is_class_editor_disabled(class_name: StringName) -> bool const`: Returns `true` if editing for the class specified by `class_name` is disabled. When disabled, the class will still appear in the Create New Node dialog but the Inspector will be read-only when selecting a node that extends the class.
- `is_class_property_disabled(class_name: StringName, property: StringName) -> bool const`: Returns `true` if `property` is disabled in the class specified by `class_name`. When a property is disabled, it won't appear in the Inspector when selecting a node that extends the class specified by `class_name`.
- `is_feature_disabled(feature: int) -> bool const`: Returns `true` if the `feature` is disabled. When a feature is disabled, it will disappear from the editor entirely.
- `load_from_file(path: String) -> int`: Loads an editor feature profile from a file. The file must follow the JSON format obtained by using the feature profile manager's `Export` button or the `save_to_file` method.
- `save_to_file(path: String) -> int`: Saves the editor feature profile to a file in JSON format. It can then be imported using the feature profile manager's `Import` button or the `load_from_file` method.
- `set_disable_class(class_name: StringName, disable: bool) -> void`: If `disable` is `true`, disables the class specified by `class_name`. When disabled, the class won't appear in the Create New Node dialog.
- `set_disable_class_editor(class_name: StringName, disable: bool) -> void`: If `disable` is `true`, disables editing for the class specified by `class_name`. When disabled, the class will still appear in the Create New Node dialog but the Inspector will be read-only when selecting a node that extends the class.
- `set_disable_class_property(class_name: StringName, property: StringName, disable: bool) -> void`: If `disable` is `true`, disables editing for `property` in the class specified by `class_name`. When a property is disabled, it won't appear in the Inspector when selecting a node that extends the class specified by `class_name`.
- `set_disable_feature(feature: int, disable: bool) -> void`: If `disable` is `true`, disables the editor feature specified in `feature`. When a feature is disabled, it will disappear from the editor entirely.

## Constants

- `FEATURE_3D = 0 [Feature]`: The 3D editor. If this feature is disabled, the 3D editor won't display but 3D nodes will still display in the Create New Node dialog.
- `FEATURE_SCRIPT = 1 [Feature]`: The Script tab, which contains the script editor and class reference browser. If this feature is disabled, the Script tab won't display.
- `FEATURE_ASSET_LIB = 2 [Feature]`: The Asset Store tab. If this feature is disabled, the Asset Store tab won't display.
- `FEATURE_SCENE_TREE = 3 [Feature]`: Scene tree editing. If this feature is disabled, the Scene tree dock will still be visible but will be read-only.
- `FEATURE_NODE_DOCK = 4 [Feature]` **deprecated** Replaced by the Signals and Groups docks.: The Node dock. If this feature is disabled, signals and groups won't be visible and modifiable from the editor.
- `FEATURE_FILESYSTEM_DOCK = 5 [Feature]`: The FileSystem dock. If this feature is disabled, the FileSystem dock won't be visible.
- `FEATURE_IMPORT_DOCK = 6 [Feature]`: The Import dock. If this feature is disabled, the Import dock won't be visible.
- `FEATURE_HISTORY_DOCK = 7 [Feature]`: The History dock. If this feature is disabled, the History dock won't be visible.
- `FEATURE_GAME = 8 [Feature]` *(since 4.4)*: The Game tab, which allows embedding the game window and selecting nodes by clicking inside of it. If this feature is disabled, the Game tab won't display.
- `FEATURE_SIGNALS_DOCK = 9 [Feature]` *(since 4.6)*: The Signals dock. If this feature is disabled, signals won't be visible and modifiable from the editor.
- `FEATURE_GROUPS_DOCK = 10 [Feature]` *(since 4.6)*: The Groups dock. If this feature is disabled, groups won't be visible and modifiable from the editor.
- `FEATURE_MAX = 11 [Feature]`: Represents the size of the `Feature` enum.

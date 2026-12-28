# FileSystemDock (Godot 4.8)

Inherits: `EditorDock`

Godot editor's dock for managing files in the project.

## Methods

- `add_resource_tooltip_plugin(plugin: EditorResourceTooltipPlugin) -> void` *(since 4.1)*: Registers a new `EditorResourceTooltipPlugin`.
- `navigate_to_path(path: String) -> void`: Sets the given `path` as currently selected, ensuring that the selected file/directory is visible.
- `remove_resource_tooltip_plugin(plugin: EditorResourceTooltipPlugin) -> void` *(since 4.1)*: Removes an `EditorResourceTooltipPlugin`. Fails if the plugin wasn't previously added.

## Signals

- `display_mode_changed()`: Emitted when the user switches file display mode or split mode.
- `file_removed(file: String)`: Emitted when the given `file` was removed.
- `files_moved(old_file: String, new_file: String)`: Emitted when a file is moved from `old_file` path to `new_file` path.
- `folder_color_changed()` *(since 4.3)*: Emitted when folders change color.
- `folder_moved(old_folder: String, new_folder: String)`: Emitted when a folder is moved from `old_folder` path to `new_folder` path.
- `folder_removed(folder: String)`: Emitted when the given `folder` was removed.
- `inherit(file: String)`: Emitted when a new scene is created that inherits the scene at `file` path.
- `instantiate(files: PackedStringArray)`: Emitted when the given scenes are being instantiated in the editor.
- `resource_removed(resource: Resource)`: Emitted when an external `resource` had its file removed.
- `selection_changed()` *(since 4.6)*: Emitted when the selection changes. Use `EditorInterface.get_selected_paths` in the connected method to get the selected paths.

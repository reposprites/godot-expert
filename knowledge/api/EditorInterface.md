# EditorInterface (Godot 4.8)

Inherits: `Object`

Godot editor's interface.

## Properties

- `distraction_free_mode: bool`: If `true`, enables distraction-free mode which hides side docks to increase the space available for the main view.
- `movie_maker_enabled: bool` *(since 4.1)*: If `true`, the Movie Maker mode is enabled in the editor. See `MovieWriter` for more information.

## Methods

- `add_root_node(node: Node) -> void` *(since 4.6)*: Makes `node` root of the currently opened scene. Only works if the scene is empty. If the `node` is a scene instance, an inheriting scene will be created.
- `close_scene() -> int` *(since 4.5)*: Closes the currently active scene, discarding any pending changes in the process. Returns `OK` on success or `ERR_DOES_NOT_EXIST` if there is no scene to close.
- `edit_node(node: Node) -> void`: Edits the given `Node`. The node will be also selected if it's inside the scene tree.
- `edit_resource(resource: Resource) -> void`: Edits the given `Resource`. If the resource is a `Script` you can also edit it with `edit_script` to specify the line and column position.
- `edit_script(script: Script, line: int = -1, column: int = 0, grab_focus: bool = true) -> void`: Edits the given `Script`. The line and column on which to open the script can also be specified. The script will be open with the user-configured editor for the script's language which may be an external editor.
- `get_base_control() -> Control const`: Returns the main container of Godot editor's window. For example, you can use it to retrieve the size of the container and place your controls accordingly.
- `get_command_palette() -> EditorCommandPalette const`: Returns the editor's `EditorCommandPalette` instance.
- `get_current_directory() -> String const`: Returns the current directory being viewed in the `FileSystemDock`. If a file is selected, its base directory will be returned using `String.get_base_dir` instead.
- `get_current_feature_profile() -> String const` *(since 4.2)*: Returns the name of the currently activated feature profile. If the default profile is currently active, an empty string is returned instead.
- `get_current_path() -> String const`: Returns the current path being viewed in the `FileSystemDock`.
- `get_dock_by_name(name: String) -> EditorDock` *(since 4.8)*: Returns an `EditorDock` with the specified `name`. `name` must match the original (untranslated) title of the tab in question exactly (e.g., `2D`, `Scene`, `Audio`). Returns `null` if the dock was not found.
- `get_edited_scene_root() -> Node const`: Returns the edited (current) scene's root `Node`.
- `get_editor_language() -> String const` *(since 4.6)*: Returns the language currently used for the editor interface.
- `get_editor_main_screen() -> VBoxContainer const` **deprecated** This method no longer returns the main screen. Only used for legacy main screen plugins.: Returns the editor control responsible for legacy main screen plugins and tools.
- `get_editor_paths() -> EditorPaths const`: Returns the `EditorPaths` singleton.
- `get_editor_scale() -> float const`: Returns the actual scale of the editor UI (`1.0` being 100% scale). This can be used to adjust position and dimensions of the UI added by plugins.
- `get_editor_settings() -> EditorSettings const`: Returns the editor's `EditorSettings` instance.
- `get_editor_theme() -> Theme const` *(since 4.2)*: Returns the editor's `Theme`.
- `get_editor_toaster() -> EditorToaster const` *(since 4.4)*: Returns the editor's `EditorToaster`.
- `get_editor_undo_redo() -> EditorUndoRedoManager const` *(since 4.4)*: Returns the editor's `EditorUndoRedoManager`.
- `get_editor_viewport_2d() -> SubViewport const` *(since 4.2)*: Returns the 2D editor `SubViewport`. It does not have a camera. Instead, the view transforms are done directly and can be accessed with `Viewport.global_canvas_transform`.
- `get_editor_viewport_3d(idx: int = 0) -> SubViewport const` *(since 4.2)*: Returns the specified 3D editor `SubViewport`, from `0` to `3`. The viewport can be used to access the active editor cameras with `Viewport.get_camera_3d`.
- `get_file_system_dock() -> FileSystemDock const`: Returns the editor's `FileSystemDock` instance.
- `get_inspector() -> EditorInspector const`: Returns the editor's `EditorInspector` instance.
- `get_node_3d_rotate_snap() -> float const` *(since 4.6)*: Returns the amount of degrees the 3D editor's rotational snapping is set to.
- `get_node_3d_scale_snap() -> float const` *(since 4.6)*: Returns the amount of units the 3D editor's scale snapping is set to.
- `get_node_3d_translate_snap() -> float const` *(since 4.6)*: Returns the amount of units the 3D editor's translation snapping is set to.
- `get_open_scene_roots() -> Node[] const` *(since 4.5)*: Returns an array with references to the root nodes of the currently opened scenes.
- `get_open_scenes() -> PackedStringArray const`: Returns an array with the file paths of the currently opened scenes.
- `get_playing_scene() -> String const`: Returns the name of the scene that is being played. If no scene is currently being played, returns an empty string.
- `get_resource_filesystem() -> EditorFileSystem const`: Returns the editor's `EditorFileSystem` instance.
- `get_resource_previewer() -> EditorResourcePreview const`: Returns the editor's `EditorResourcePreview` instance.
- `get_scene_paint_2d() -> ScenePaint2DEditor const` *(since 4.8)*: Returns the editor's `ScenePaint2DEditor` instance.
- `get_script_editor() -> ScriptEditor const`: Returns the editor's `ScriptEditor` instance.
- `get_selected_paths() -> PackedStringArray const`: Returns an array containing the paths of the currently selected files (and directories) in the `FileSystemDock`.
- `get_selection() -> EditorSelection const`: Returns the editor's `EditorSelection` instance.
- `get_unsaved_scenes() -> PackedStringArray const` *(since 4.7)*: Returns an array of file paths of currently unsaved scenes.
- `inspect_object(object: Object, for_property: String = "", inspector_only: bool = false) -> void`: Shows the given property on the given `object` in the editor's Inspector dock. If `inspector_only` is `true`, plugins will not attempt to edit `object`.
- `is_exiting() -> bool const` *(since 4.8)*: Returns `true` if the editor is currently exiting.
- `is_multi_window_enabled() -> bool const` *(since 4.3)*: Returns `true` if multiple window support is enabled in the editor. Multiple window support is enabled if `all` of these statements are true:
- `is_node_3d_snap_enabled() -> bool const` *(since 4.6)*: Returns `true` if the 3D editor currently has snapping mode enabled, and `false` otherwise.
- `is_object_edited(object: Object) -> bool const` *(since 4.6)*: Returns `true` if the object has been marked as edited through `set_object_edited`.
- `is_playing_scene() -> bool const`: Returns `true` if a scene is currently being played, `false` otherwise. Paused scenes are considered as being played.
- `is_plugin_enabled(plugin: String) -> bool const`: Returns `true` if the specified `plugin` is enabled. The plugin name is the same as its directory name.
- `make_mesh_previews(meshes: Mesh[], preview_size: int) -> Texture2D[]`: Returns mesh previews rendered at the given size as an `Array` of `Texture2D`s.
- `mark_scene_as_unsaved() -> void` *(since 4.1)*: Marks the current scene tab as unsaved.
- `open_scene_from_path(scene_filepath: String, set_inherited: bool = false) -> void`: Opens the scene at the given path. If `set_inherited` is `true`, creates a new inherited scene.
- `play_current_scene() -> void`: Plays the currently active scene.
- `play_custom_scene(scene_filepath: String) -> void`: Plays the scene specified by its filepath.
- `play_main_scene() -> void`: Plays the main scene.
- `popup_create_dialog(callback: Callable, base_type: StringName = "", current_type: String = "", dialog_title: String = "", type_blocklist: StringName[] = []) -> void` *(since 4.4)*: Pops up an editor dialog for creating an object.
- `popup_dialog(dialog: Window, rect: Rect2i = Rect2i(0, 0, 0, 0)) -> void` *(since 4.1)*: Pops up the `dialog` in the editor UI with `Window.popup_exclusive`. The dialog must have no current parent, otherwise the method fails.
- `popup_dialog_centered(dialog: Window, minsize: Vector2i = Vector2i(0, 0)) -> void` *(since 4.1)*: Pops up the `dialog` in the editor UI with `Window.popup_exclusive_centered`. The dialog must have no current parent, otherwise the method fails.
- `popup_dialog_centered_clamped(dialog: Window, minsize: Vector2i = Vector2i(0, 0), fallback_ratio: float = 0.75) -> void` *(since 4.1)*: Pops up the `dialog` in the editor UI with `Window.popup_exclusive_centered_clamped`. The dialog must have no current parent, otherwise the method fails.
- `popup_dialog_centered_ratio(dialog: Window, ratio: float = 0.8) -> void` *(since 4.1)*: Pops up the `dialog` in the editor UI with `Window.popup_exclusive_centered_ratio`. The dialog must have no current parent, otherwise the method fails.
- `popup_method_selector(object: Object, callback: Callable, current_value: String = "") -> void` *(since 4.4)*: Pops up an editor dialog for selecting a method from `object`. The `callback` must take a single argument of type `String` which will contain the name of the selected method or be empty if the dialog is canceled. If `current_value` is provided, the method will be selected automatically in the method list, if it exists.
- `popup_node_selector(callback: Callable, valid_types: StringName[] = [], current_value: Node = null) -> void` *(since 4.3)*: Pops up an editor dialog for selecting a `Node` from the edited scene. The `callback` must take a single argument of type `NodePath`. It is called on the selected `NodePath` or the empty path `^""` if the dialog is canceled. If `valid_types` is provided, the dialog will only show Nodes that match one of the listed Node types. If `current_value` is provided, the Node will be automatically selected in the tree, if it exists.
- `popup_property_selector(object: Object, callback: Callable, type_filter: PackedInt32Array = PackedInt32Array(), current_value: String = "") -> void` *(since 4.3)*: Pops up an editor dialog for selecting properties from `object`. The `callback` must take a single argument of type `NodePath`. It is called on the selected property path (see `NodePath.get_as_property_path`) or the empty path `^""` if the dialog is canceled. If `type_filter` is provided, the dialog will only show properties that match one of the listed `Variant.Type` values. If `current_value` is provided, the property will be selected automatically in the property list, if it exists.
- `popup_quick_open(callback: Callable, base_types: StringName[] = []) -> void` *(since 4.4)*: Pops up an editor dialog for quick selecting a resource file. The `callback` must take a single argument of type `String` which will contain the path of the selected resource or be empty if the dialog is canceled. If `base_types` is provided, the dialog will only show resources that match these types. Only types deriving from `Resource` are supported.
- `reload_scene_from_path(scene_filepath: String) -> void`: Reloads the scene at the given path. Fails if the scene is not open.
- `restart_editor(save: bool = true) -> void`: Restarts the editor. This closes the editor and then opens the same project. If `save` is `true`, the project will be saved before restarting.
- `save_all_scenes() -> void` *(since 4.2)*: Saves all opened scenes in the editor.
- `save_scene() -> int`: Saves the currently active scene. Returns either `OK` or `ERR_CANT_CREATE`.
- `save_scene_as(path: String, with_preview: bool = true) -> void`: Saves the currently active scene as a file at `path`.
- `select_file(file: String) -> void`: Selects the file, with the path provided by `file`, in the FileSystem dock.
- `set_current_feature_profile(profile_name: String) -> void` *(since 4.2)*: Selects and activates the specified feature profile with the given `profile_name`. Set `profile_name` to an empty string to reset to the default feature profile.
- `set_main_screen_editor(name: String) -> void` **deprecated** Use `get_dock_by_name` with `EditorDock.make_visible` instead.: Sets the editor's current main screen to the one specified in `name`. `name` must match the title of the tab in question exactly (e.g. `2D`, `3D`, `Script`, `Game`, or `Asset Store` for default tabs).
- `set_object_edited(object: Object, edited: bool) -> void` *(since 4.6)*: If `edited` is `true`, the object is marked as edited.
- `set_plugin_enabled(plugin: String, enabled: bool) -> void`: Sets the enabled status of a plugin. The plugin name is the same as its directory name.
- `stop_playing_scene() -> void`: Stops the scene that is currently playing.

## Removed (do NOT use, old AI training data may still suggest these)

- `is_movie_maker_enabled() -> bool const` (last seen in 4.0)
- `set_movie_maker_enabled(enabled: bool) -> void` (last seen in 4.0)

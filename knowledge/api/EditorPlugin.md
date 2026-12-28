# EditorPlugin (Godot 4.8)

Inherits: `Node`

Used by the editor to extend its functionality.

## Methods

- `_apply_changes() -> void virtual`: This method is called when the editor is about to save the project, switch to another tab, etc. It asks the plugin to apply any pending state changes to ensure consistency.
- `_build() -> bool virtual`: This method is called when the editor is about to run the project. The plugin can then perform required operations before the project runs.
- `_clear() -> void virtual`: Clear all the state and reset the object being edited to zero. This ensures your plugin does not keep editing a currently existing node, or a node from the wrong scene.
- `_disable_plugin() -> void virtual`: Called by the engine when the user disables the `EditorPlugin` in the Plugin tab of the project settings window.
- `_edit(object: Object) -> void virtual`: This function is used for plugins that edit specific object types (nodes or resources). It requests the editor to edit the given object.
- `_enable_plugin() -> void virtual`: Called by the engine when the user enables the `EditorPlugin` in the Plugin tab of the project settings window.
- `_forward_3d_draw_over_viewport(viewport_control: Control) -> void virtual`: Called by the engine when the 3D editor's viewport is updated. `viewport_control` is an overlay on top of the viewport and it can be used for drawing. You can update the viewport manually by calling `update_overlays`.
- `_forward_3d_force_draw_over_viewport(viewport_control: Control) -> void virtual`: This method is the same as `_forward_3d_draw_over_viewport`, except it draws on top of everything. Useful when you need an extra layer that shows over anything else.
- `_forward_3d_gui_input(viewport_camera: Camera3D, event: InputEvent) -> int virtual`: Called when there is a root node in the current edited scene, `_handles` is implemented, and an `InputEvent` happens in the 3D viewport. The return value decides whether the `InputEvent` is consumed or forwarded to other `EditorPlugin`s. See `AfterGUIInput` for options.
- `_forward_canvas_draw_over_viewport(viewport_control: Control) -> void virtual`: Called by the engine when the 2D editor's viewport is updated. `viewport_control` is an overlay on top of the viewport and it can be used for drawing. You can update the viewport manually by calling `update_overlays`.
- `_forward_canvas_force_draw_over_viewport(viewport_control: Control) -> void virtual`: This method is the same as `_forward_canvas_draw_over_viewport`, except it draws on top of everything. Useful when you need an extra layer that shows over anything else.
- `_forward_canvas_gui_input(event: InputEvent) -> bool virtual`: Called when there is a root node in the current edited scene, `_handles` is implemented, and an `InputEvent` happens in the 2D viewport. If this method returns `true`, `event` is intercepted by this `EditorPlugin`, otherwise `event` is forwarded to other Editor classes.
- `_get_breakpoints() -> PackedStringArray virtual const`: This is for editors that edit script-based objects. You can return a list of breakpoints in the format (`script:line`), for example: `res://path_to_script.gd:25`.
- `_get_plugin_icon() -> Texture2D virtual const` **deprecated** Use `EditorDock.dock_icon` of a main screen dock.: Override this method in your plugin to return a `Texture2D` in order to give it an icon.
- `_get_plugin_name() -> String virtual const`: Override this method in your plugin to provide the name of the plugin when displayed in the Godot editor.
- `_get_state() -> Dictionary virtual const`: Override this method to provide a state data you want to be saved, like view position, grid settings, folding, etc. This is used when saving the scene (so state is kept when opening it again) and for switching tabs (so state can be restored when the tab returns). This data is automatically saved for each scene in an `editstate` file in the editor metadata folder. If you want to store global (scene-independent) editor data for your plugin, you can use `_get_window_layout` instead.
- `_get_unsaved_status(for_scene: String) -> String virtual const` *(since 4.2)*: Override this method to provide a custom message that lists unsaved changes. The editor will call this method when exiting or when closing a scene, and display the returned string in a confirmation dialog. Return empty string if the plugin has no unsaved changes.
- `_get_window_layout(configuration: ConfigFile) -> void virtual`: Override this method to provide the GUI layout of the plugin or any other data you want to be stored. This is used to save the project's editor layout when `queue_save_layout` is called or the editor layout was changed (for example changing the position of a dock). The data is stored in the `editor_layout.cfg` file in the editor metadata directory.
- `_handles(object: Object) -> bool virtual const`: Implement this function if your plugin edits a specific type of object (Resource or Node). If you return `true`, then you will get the functions `_edit` and `_make_visible` called when the editor requests them. If you have declared the methods `_forward_canvas_gui_input` and `_forward_3d_gui_input` these will be called too.
- `_has_main_screen() -> bool virtual const` **deprecated** Use `add_dock` instead, with `EditorDock.default_slot` set to `EditorDock.DOCK_SLOT_MAIN_SCREEN`.: Return `true` if this is a main screen editor plugin (it goes in the workspace selector together with `2D`, `3D`, `Script`, `Game`, and `Asset Store`).
- `_make_visible(visible: bool) -> void virtual`: This function will be called when the editor is requested to become visible. It is used for plugins that edit a specific object type.
- `_run_scene(scene: String, args: PackedStringArray) -> PackedStringArray virtual const` *(since 4.6)*: This function is called when an individual scene is about to be played in the editor. `args` is a list of command line arguments that will be passed to the new Godot instance, which will be replaced by the list returned by this function.
- `_save_external_data() -> void virtual`: This method is called after the editor saves the project or when it's closed. It asks the plugin to save edited external scenes/resources.
- `_set_state(state: Dictionary) -> void virtual`: Restore the state saved by `_get_state`. This method is called when the current scene tab is changed in the editor.
- `_set_window_layout(configuration: ConfigFile) -> void virtual`: Restore the plugin GUI layout and data saved by `_get_window_layout`. This method is called for every plugin on editor startup. Use the provided `configuration` file to read your saved data.
- `add_autoload_singleton(name: String, path: String) -> void`: Adds a script at `path` to the Autoload list as `name`.
- `add_context_menu_plugin(slot: int, plugin: EditorContextMenuPlugin) -> void` *(since 4.4)*: Adds a plugin to the context menu. `slot` is the context menu where the plugin will be added.
- `add_control_to_bottom_panel(control: Control, title: String, shortcut: Shortcut = null) -> Button` **deprecated** Use `add_dock` instead, with `EditorDock.default_slot` set to `EditorDock.DOCK_SLOT_BOTTOM`.: Adds a control to the bottom panel (together with Output, Debug, Animation, etc.). Returns a reference to a button that is outside the scene tree. It's up to you to hide/show the button when needed. When your plugin is deactivated, make sure to remove your custom control with `remove_control_from_bottom_panel` and free it with `Node.queue_free`.
- `add_control_to_container(container: int, control: Control) -> void`: Adds a custom control to a container in the editor UI.
- `add_control_to_dock(slot: int, control: Control, shortcut: Shortcut = null) -> void` **deprecated** Use `add_dock` instead.: Adds the control to a specific dock slot.
- `add_custom_type(type: String, base: String, script: Script, icon: Texture2D) -> void`: Adds a custom type, which will appear in the list of nodes or resources.
- `add_debugger_plugin(script: EditorDebuggerPlugin) -> void`: Adds a `Script` as debugger plugin to the Debugger. The script must extend `EditorDebuggerPlugin`.
- `add_dock(dock: EditorDock) -> void` *(since 4.6)*: Adds a new dock.
- `add_export_platform(platform: EditorExportPlatform) -> void` *(since 4.4)*: Registers a new `EditorExportPlatform`. Export platforms provides functionality of exporting to the specific platform.
- `add_export_plugin(plugin: EditorExportPlugin) -> void`: Registers a new `EditorExportPlugin`. Export plugins are used to perform tasks when the project is being exported.
- `add_import_plugin(importer: EditorImportPlugin, first_priority: bool = false) -> void`: Registers a new `EditorImportPlugin`. Import plugins are used to import custom and unsupported assets as a custom `Resource` type.
- `add_inspector_plugin(plugin: EditorInspectorPlugin) -> void`: Registers a new `EditorInspectorPlugin`. Inspector plugins are used to extend `EditorInspector` and provide custom configuration tools for your object's properties.
- `add_node_3d_gizmo_plugin(plugin: EditorNode3DGizmoPlugin) -> void`: Registers a new `EditorNode3DGizmoPlugin`. Gizmo plugins are used to add custom gizmos to the 3D preview viewport for a `Node3D`.
- `add_resource_conversion_plugin(plugin: EditorResourceConversionPlugin) -> void`: Registers a new `EditorResourceConversionPlugin`. Resource conversion plugins are used to add custom resource converters to the editor inspector.
- `add_scene_format_importer_plugin(scene_format_importer: EditorSceneFormatImporter, first_priority: bool = false) -> void`: Registers a new `EditorSceneFormatImporter`. Scene importers are used to import custom 3D asset formats as scenes.
- `add_scene_post_import_plugin(scene_import_plugin: EditorScenePostImportPlugin, first_priority: bool = false) -> void`: Add an `EditorScenePostImportPlugin`. These plugins allow customizing the import process of 3D assets by adding new options to the import dialogs.
- `add_tool_menu_item(name: String, callable: Callable) -> void`: Adds a custom menu item to `Project > Tools` named `name`. When clicked, the provided `callable` will be called.
- `add_tool_submenu_item(name: String, submenu: PopupMenu) -> void`: Adds a custom `PopupMenu` submenu under `Project > Tools >` `name`. Use `remove_tool_menu_item` on plugin clean up to remove the menu.
- `add_translation_parser_plugin(parser: EditorTranslationParserPlugin) -> void`: Registers a custom translation parser plugin for extracting translatable strings from custom files.
- `add_undo_redo_inspector_hook_callback(callable: Callable) -> void`: Hooks a callback into the undo/redo action creation when a property is modified in the inspector. This allows, for example, to save other properties that may be lost when a given property is modified.
- `get_editor_interface() -> EditorInterface` **deprecated** `EditorInterface` is a global singleton and can be accessed directly by its name.: Returns the `EditorInterface` singleton instance.
- `get_export_as_menu() -> PopupMenu`: Returns the `PopupMenu` under `Scene > Export As...`.
- `get_plugin_version() -> String const` *(since 4.2)*: Provide the version of the plugin declared in the `plugin.cfg` config file.
- `get_script_create_dialog() -> ScriptCreateDialog`: Gets the Editor's dialog used for making scripts.
- `get_undo_redo() -> EditorUndoRedoManager`: Gets the undo/redo object. Most actions in the editor can be undoable, so use this object to make sure this happens when it's worth it.
- `hide_bottom_panel() -> void`: Minimizes the bottom panel.
- `make_bottom_panel_item_visible(item: Control) -> void`: Makes a specific item in the bottom panel visible.
- `queue_save_layout() -> void`: Queue save the project's editor layout.
- `remove_autoload_singleton(name: String) -> void`: Removes an Autoload `name` from the list.
- `remove_context_menu_plugin(plugin: EditorContextMenuPlugin) -> void` *(since 4.4)*: Removes the specified context menu plugin.
- `remove_control_from_bottom_panel(control: Control) -> void` **deprecated** Use `remove_dock` instead.: Removes the control from the bottom panel. You have to manually `Node.queue_free` the control.
- `remove_control_from_container(container: int, control: Control) -> void`: Removes the control from the specified container. You have to manually `Node.queue_free` the control.
- `remove_control_from_docks(control: Control) -> void` **deprecated** Use `remove_dock` instead.: Removes the control from the dock. You have to manually `Node.queue_free` the control.
- `remove_custom_type(type: String) -> void`: Removes a custom type added by `add_custom_type`.
- `remove_debugger_plugin(script: EditorDebuggerPlugin) -> void`: Removes the debugger plugin with given script from the Debugger.
- `remove_dock(dock: EditorDock) -> void` *(since 4.6)*: Removes `dock` from the available docks. You should manually call `Node.queue_free` to free it.
- `remove_export_platform(platform: EditorExportPlatform) -> void` *(since 4.4)*: Removes an export platform registered by `add_export_platform`.
- `remove_export_plugin(plugin: EditorExportPlugin) -> void`: Removes an export plugin registered by `add_export_plugin`.
- `remove_import_plugin(importer: EditorImportPlugin) -> void`: Removes an import plugin registered by `add_import_plugin`.
- `remove_inspector_plugin(plugin: EditorInspectorPlugin) -> void`: Removes an inspector plugin registered by `add_inspector_plugin`.
- `remove_node_3d_gizmo_plugin(plugin: EditorNode3DGizmoPlugin) -> void`: Removes a gizmo plugin registered by `add_node_3d_gizmo_plugin`.
- `remove_resource_conversion_plugin(plugin: EditorResourceConversionPlugin) -> void`: Removes a resource conversion plugin registered by `add_resource_conversion_plugin`.
- `remove_scene_format_importer_plugin(scene_format_importer: EditorSceneFormatImporter) -> void`: Removes a scene format importer registered by `add_scene_format_importer_plugin`.
- `remove_scene_post_import_plugin(scene_import_plugin: EditorScenePostImportPlugin) -> void`: Remove the `EditorScenePostImportPlugin`, added with `add_scene_post_import_plugin`.
- `remove_tool_menu_item(name: String) -> void`: Removes a menu `name` from `Project > Tools`.
- `remove_translation_parser_plugin(parser: EditorTranslationParserPlugin) -> void`: Removes a custom translation parser plugin registered by `add_translation_parser_plugin`.
- `remove_undo_redo_inspector_hook_callback(callable: Callable) -> void`: Removes a callback previously added by `add_undo_redo_inspector_hook_callback`.
- `set_dock_tab_icon(control: Control, icon: Texture2D) -> void` *(since 4.3)* **deprecated** Use `EditorDock.dock_icon` instead.: Sets the tab icon for the given control in a dock slot. Setting to `null` removes the icon.
- `set_force_draw_over_forwarding_enabled() -> void`: Enables calling of `_forward_canvas_force_draw_over_viewport` for the 2D editor and `_forward_3d_force_draw_over_viewport` for the 3D editor when their viewports are updated. You need to call this method only once and it will work permanently for this plugin.
- `set_input_event_forwarding_always_enabled() -> void`: Use this method if you always want to receive inputs from 3D view screen inside `_forward_3d_gui_input`. It might be especially usable if your plugin will want to use raycast in the scene.
- `update_overlays() -> int const`: Updates the overlays of the 2D and 3D editor viewport. Causes methods `_forward_canvas_draw_over_viewport`, `_forward_canvas_force_draw_over_viewport`, `_forward_3d_draw_over_viewport` and `_forward_3d_force_draw_over_viewport` to be called.

## Signals

- `main_screen_changed(screen_name: String)`: Emitted when user changes the workspace (`2D`, `3D`, `Script`, `Game`, `Asset Store`). Also works with custom screens defined by plugins.
- `project_settings_changed()` **deprecated** Use `ProjectSettings.settings_changed` instead.: Emitted when any project setting has changed.
- `resource_saved(resource: Resource)`: Emitted when the given `resource` was saved on disc. See also `scene_saved`.
- `scene_changed(scene_root: Node)`: Emitted when the scene is changed in the editor. The argument will return the root node of the scene that has just become active. If this scene is new and empty, the argument will be `null`.
- `scene_closed(filepath: String)`: Emitted when user closes a scene. The argument is a file path to the closed scene.
- `scene_saved(filepath: String)` *(since 4.3)*: Emitted when a scene was saved on disc. The argument is a file path to the saved scene. See also `resource_saved`.

## Constants

- `CONTAINER_TOOLBAR = 0 [CustomControlContainer]`: Main editor toolbar, next to play buttons.
- `CONTAINER_SPATIAL_EDITOR_MENU = 1 [CustomControlContainer]`: The toolbar that appears when 3D editor is active.
- `CONTAINER_SPATIAL_EDITOR_SIDE_LEFT = 2 [CustomControlContainer]`: Left sidebar of the 3D editor.
- `CONTAINER_SPATIAL_EDITOR_SIDE_RIGHT = 3 [CustomControlContainer]`: Right sidebar of the 3D editor.
- `CONTAINER_SPATIAL_EDITOR_BOTTOM = 4 [CustomControlContainer]`: Bottom panel of the 3D editor.
- `CONTAINER_CANVAS_EDITOR_MENU = 5 [CustomControlContainer]`: The toolbar that appears when 2D editor is active.
- `CONTAINER_CANVAS_EDITOR_SIDE_LEFT = 6 [CustomControlContainer]`: Left sidebar of the 2D editor.
- `CONTAINER_CANVAS_EDITOR_SIDE_RIGHT = 7 [CustomControlContainer]`: Right sidebar of the 2D editor.
- `CONTAINER_CANVAS_EDITOR_BOTTOM = 8 [CustomControlContainer]`: Bottom panel of the 2D editor.
- `CONTAINER_INSPECTOR_BOTTOM = 9 [CustomControlContainer]`: Bottom section of the inspector.
- `CONTAINER_PROJECT_SETTING_TAB_LEFT = 10 [CustomControlContainer]`: Tab of Project Settings dialog, to the left of other tabs.
- `CONTAINER_PROJECT_SETTING_TAB_RIGHT = 11 [CustomControlContainer]`: Tab of Project Settings dialog, to the right of other tabs.
- `DOCK_SLOT_NONE = -1 [DockSlot]` *(since 4.6)*: The dock is closed.
- `DOCK_SLOT_LEFT_UL = 0 [DockSlot]`: Dock slot, left side, upper-left (empty in default layout).
- `DOCK_SLOT_LEFT_BL = 1 [DockSlot]`: Dock slot, left side, bottom-left (empty in default layout).
- `DOCK_SLOT_LEFT_UR = 2 [DockSlot]`: Dock slot, left side, upper-right (in default layout includes Scene and Import docks).
- `DOCK_SLOT_LEFT_BR = 3 [DockSlot]`: Dock slot, left side, bottom-right (in default layout includes FileSystem dock).
- `DOCK_SLOT_RIGHT_UL = 4 [DockSlot]`: Dock slot, right side, upper-left (in default layout includes Inspector, Node, and History docks).
- `DOCK_SLOT_RIGHT_BL = 5 [DockSlot]`: Dock slot, right side, bottom-left (empty in default layout).
- `DOCK_SLOT_RIGHT_UR = 6 [DockSlot]`: Dock slot, right side, upper-right (empty in default layout).
- `DOCK_SLOT_RIGHT_BR = 7 [DockSlot]`: Dock slot, right side, bottom-right (empty in default layout).
- `DOCK_SLOT_BOTTOM = 8 [DockSlot]` *(since 4.6)*: Bottom panel.
- `DOCK_SLOT_MAX = 9 [DockSlot]`: Represents the size of the `DockSlot` enum.
- `AFTER_GUI_INPUT_PASS = 0 [AfterGUIInput]`: Forwards the `InputEvent` to other EditorPlugins.
- `AFTER_GUI_INPUT_STOP = 1 [AfterGUIInput]`: Prevents the `InputEvent` from reaching other Editor classes.
- `AFTER_GUI_INPUT_CUSTOM = 2 [AfterGUIInput]`: Pass the `InputEvent` to other editor plugins except the main `Node3D` one. This can be used to prevent node selection changes and work with sub-gizmos instead.

# EditorContextMenuPlugin (Godot 4.8)

Inherits: `RefCounted`
New in 4.4

Plugin for adding custom context menus in the editor.

## Methods

- `_get_menu_options(data: Dictionary[StringName, Variant]) -> void virtual` *(since 4.8)*: Called when creating a context menu, custom options can be added by using the `add_context_menu_item` or `add_context_menu_item_from_shortcut` functions. `data` contains the context data, which differs depending on the context menu slot. See the descriptions of `ContextMenuSlot` for more information.
- `_popup_menu(paths: PackedStringArray) -> void virtual` **deprecated** Use `_get_menu_options` instead.: `Note:` Implementing this method makes the shortcut callbacks receive legacy data (for compatibility reasons).
- `add_context_menu_item(name: String, callback: Callable, icon: Texture2D = null) -> void`: Add custom option to the context menu of the plugin's specified slot. `callback` should be a method that takes a single argument of type `Dictionary`. It will be called when the option is activated and the data received in the callback is the same as in `_get_menu_options`.
- `add_context_menu_item_from_shortcut(name: String, shortcut: Shortcut, icon: Texture2D = null) -> void`: Add custom option to the context menu of the plugin's specified slot. The option will have the `shortcut` assigned and reuse its callback. The shortcut has to be registered beforehand with `add_menu_shortcut`.
- `add_context_submenu_item(name: String, menu: PopupMenu, icon: Texture2D = null) -> void`: Add a submenu to the context menu of the plugin's specified slot. The submenu is not automatically handled, you need to connect to its signals yourself. Also the submenu is freed on every popup, so provide a new `PopupMenu` every time.
- `add_menu_shortcut(shortcut: Shortcut, callback: Callable) -> void`: Registers a shortcut associated with the plugin's context menu. This method should be called once (e.g. in the plugin's `Object._init`). `callback` will be called when user presses the specified `shortcut` while the menu's context is in effect (e.g. FileSystem dock is focused). Callback should take single data `Dictionary`, same as in `add_context_menu_item`.

## Constants

- `CONTEXT_SLOT_SCENE_TREE = 0 [ContextMenuSlot]`: Context menu of Scene dock. The data `Dictionary` contains:
- `CONTEXT_SLOT_FILESYSTEM = 1 [ContextMenuSlot]`: Context menu of FileSystem dock. The data `Dictionary` contains:
- `CONTEXT_SLOT_SCRIPT_EDITOR = 2 [ContextMenuSlot]`: Context menu of Script editor's script tabs and Shader editor's shader tabs. The data `Dictionary` contains:
- `CONTEXT_SLOT_FILESYSTEM_CREATE = 3 [ContextMenuSlot]`: The "Create..." submenu of FileSystem dock's context menu, or the "New" section of the main context menu when empty space is clicked. The data `Dictionary` contains:
- `CONTEXT_SLOT_SCRIPT_EDITOR_CODE = 4 [ContextMenuSlot]`: Context menu of Script editor's code editor. The data `Dictionary` contains:
- `CONTEXT_SLOT_SCENE_TABS = 5 [ContextMenuSlot]`: Context menu of scene tabs. The data `Dictionary` contains:
- `CONTEXT_SLOT_2D_EDITOR = 6 [ContextMenuSlot]`: Context menu of the 2D editor's viewport. The data `Dictionary` contains:
- `CONTEXT_SLOT_INSPECTOR_PROPERTY = 7 [ContextMenuSlot]` *(since 4.7)*: Context menu of an editor property in the inspector. The data `Dictionary` contains:

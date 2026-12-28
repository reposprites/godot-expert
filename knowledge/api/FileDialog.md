# FileDialog (Godot 4.8)

Inherits: `ConfirmationDialog`

A dialog for selecting files or directories in the filesystem.

## Properties

- `access: int = 0`: The file system access scope.
- `current_dir: String`: The current working directory of the file dialog.
- `current_file: String`: The currently selected file of the file dialog.
- `current_path: String`: The currently selected file path of the file dialog.
- `deleting_enabled: bool = true` *(since 4.6)*: If `true`, the context menu will show the "Delete" option, which allows moving files and folders to trash.
- `dialog_hide_on_ok: bool = false`
- `display_mode: int = 0` *(since 4.5)*: Display mode of the dialog's file list.
- `drive_selector_enabled: bool = true` *(since 4.8)*: If `true`, shows the drive select dropdown next to the current path.
- `favorites_enabled: bool = true` *(since 4.5)*: If `true`, shows the toggle favorite button and favorite list on the left side of the dialog.
- `file_filter_toggle_enabled: bool = true` *(since 4.5)*: If `true`, shows the toggle file filter button.
- `file_mode: int = 4`: The dialog's open or save mode, which affects the selection behavior.
- `file_sort_options_enabled: bool = true` *(since 4.5)*: If `true`, shows the file sorting options button.
- `filename_filter: String = ""` *(since 4.4)*: The filter for file names (case-insensitive). When set to a non-empty string, only files that contains the substring will be shown. `filename_filter` can be edited by the user with the filter button at the top of the file dialog.
- `filters: PackedStringArray = PackedStringArray()`: The available file type filters. Each filter string in the array should be formatted like this: `*.png,*.jpg,*.jpeg;Image Files;image/png,image/jpeg`. The description text of the filter is optional and can be omitted. Both file extensions and MIME type should be always set.
- `filters_enabled: bool = true` *(since 4.8)*: If `true`, shows the file extension filter dropdown next to the file name.
- `folder_creation_enabled: bool = true` *(since 4.5)*: If `true`, shows the button for creating new directories (when using `FILE_MODE_OPEN_DIR`, `FILE_MODE_OPEN_ANY`, or `FILE_MODE_SAVE_FILE`), and the context menu will have the "New Folder..." option.
- `hidden_files_toggle_enabled: bool = true` *(since 4.5)*: If `true`, shows the toggle hidden files button.
- `layout_toggle_enabled: bool = true` *(since 4.5)*: If `true`, shows the layout switch buttons (list/thumbnails).
- `mode_overrides_title: bool = true` **deprecated** The title is automatically overridden when `Window.title` is empty.: Has no effect and always equals to `true`.
- `navigation_buttons_enabled: bool = true` *(since 4.8)*: If `true`, shows the go back/forward buttons on the toolbar.
- `option_count: int = 0` *(since 4.3)*: The number of additional `OptionButton`s and `CheckBox`es in the dialog.
- `option_{index}/default: int = 0` *(since 4.7)*: The default value for the option at `index`.
- `option_{index}/name: String = ""` *(since 4.7)*: The name of the option at `index`.
- `option_{index}/values: PackedStringArray = PackedStringArray()` *(since 4.7)*: The list of values for the option at `index`.
- `overwrite_warning_enabled: bool = true` *(since 4.6)*: If `true`, the `FileDialog` will warn the user before overwriting files in save mode.
- `recent_list_enabled: bool = true` *(since 4.5)*: If `true`, shows the recent directories list on the left side of the dialog.
- `root_subfolder: String = ""`: If non-empty, the given sub-folder will be "root" of this `FileDialog`, i.e. user won't be able to go to its parent directory.
- `show_hidden_files: bool = false`: If `true`, the dialog will show hidden files.
- `size: Vector2i = Vector2i(640, 360)` *(since 4.4)*
- `use_native_dialog: bool = false` *(since 4.2)*: If `true`, and if supported by the current `DisplayServer`, OS native dialog will be used instead of custom one.

## Methods

- `add_filter(filter: String, description: String = "", mime_type: String = "") -> void`: Adds a comma-separated file extension `filter` and comma-separated MIME type `mime_type` option to the `FileDialog` with an optional `description`, which restricts what files can be picked.
- `add_option(name: String, values: PackedStringArray, default_value_index: int) -> void` *(since 4.3)*: Adds an additional `OptionButton` to the file dialog. If `values` is empty, a `CheckBox` is added instead.
- `clear_filename_filter() -> void` *(since 4.4)*: Clear the filter for file names.
- `clear_filters() -> void`: Clear all the added filters in the dialog.
- `deselect_all() -> void`: Clear all currently selected items in the dialog.
- `get_favorite_list() -> PackedStringArray static` *(since 4.6)*: Returns the list of favorite directories, which is shared by all `FileDialog` nodes. Useful to store the list of favorites between project sessions. This method can be called only from the main thread.
- `get_line_edit() -> LineEdit`: Returns the LineEdit for the selected file.
- `get_option_default(option: int) -> int const` *(since 4.3)*: Returns the default value index of the `OptionButton` or `CheckBox` with index `option`.
- `get_option_name(option: int) -> String const` *(since 4.3)*: Returns the name of the `OptionButton` or `CheckBox` with index `option`.
- `get_option_values(option: int) -> PackedStringArray const` *(since 4.3)*: Returns an array of values of the `OptionButton` with index `option`.
- `get_recent_list() -> PackedStringArray static` *(since 4.6)*: Returns the list of recent directories, which is shared by all `FileDialog` nodes. Useful to store the list of recents between project sessions. This method can be called only from the main thread.
- `get_selected_options() -> Dictionary const` *(since 4.3)*: Returns a `Dictionary` with the selected values of the additional `OptionButton`s and/or `CheckBox`es. `Dictionary` keys are names and values are selected value indices.
- `get_vbox() -> VBoxContainer`: Returns the vertical box container of the dialog, custom controls can be added to it.
- `invalidate() -> void`: Invalidates and updates this dialog's content list.
- `is_customization_flag_enabled(flag: int) -> bool const` *(since 4.5)*: Returns `true` if the provided `flag` is enabled.
- `popup_file_dialog() -> void` *(since 4.6)*: Shows the `FileDialog` using the default size and position for file dialogs, and selects the file name if there is a current file.
- `set_customization_flag_enabled(flag: int, enabled: bool) -> void` *(since 4.5)*: Sets the specified customization `flag`, allowing to customize the features available in this `FileDialog`.
- `set_favorite_list(favorites: PackedStringArray) -> void static` *(since 4.6)*: Sets the list of favorite directories, which is shared by all `FileDialog` nodes. Useful to restore the list of favorites saved with `get_favorite_list`. This method can be called only from the main thread.
- `set_get_icon_callback(callback: Callable) -> void static` *(since 4.6)*: Sets the callback used by the `FileDialog` nodes to get a file icon, when `DISPLAY_LIST` mode is used. The callback should take a single `String` argument (file path), and return a `Texture2D`. If an invalid texture is returned, the `file` icon will be used instead.
- `set_get_thumbnail_callback(callback: Callable) -> void static` *(since 4.6)*: Sets the callback used by the `FileDialog` nodes to get a file icon, when `DISPLAY_THUMBNAILS` mode is used. The callback should take a single `String` argument (file path), and return a `Texture2D`. If an invalid texture is returned, the `file_thumbnail` icon will be used instead.
- `set_option_default(option: int, default_value_index: int) -> void` *(since 4.3)*: Sets the default value index of the `OptionButton` or `CheckBox` with index `option`.
- `set_option_name(option: int, name: String) -> void` *(since 4.3)*: Sets the name of the `OptionButton` or `CheckBox` with index `option`.
- `set_option_values(option: int, values: PackedStringArray) -> void` *(since 4.3)*: Sets the option values of the `OptionButton` with index `option`.
- `set_recent_list(recents: PackedStringArray) -> void static` *(since 4.6)*: Sets the list of recent directories, which is shared by all `FileDialog` nodes. Useful to restore the list of recents saved with `set_recent_list`. This method can be called only from the main thread.

## Signals

- `dir_selected(dir: String)`: Emitted when the user selects a directory.
- `file_selected(path: String)`: Emitted when the user selects a file by double-clicking it or pressing the `OK` button.
- `filename_filter_changed(filter: String)` *(since 4.4)*: Emitted when the filter for file names changes.
- `files_selected(paths: PackedStringArray)`: Emitted when the user selects multiple files.

## Constants

- `FILE_MODE_OPEN_FILE = 0 [FileMode]`: The dialog allows selecting one, and only one file.
- `FILE_MODE_OPEN_FILES = 1 [FileMode]`: The dialog allows selecting multiple files.
- `FILE_MODE_OPEN_DIR = 2 [FileMode]`: The dialog only allows selecting a directory, disallowing the selection of any file.
- `FILE_MODE_OPEN_ANY = 3 [FileMode]`: The dialog allows selecting one file or directory.
- `FILE_MODE_SAVE_FILE = 4 [FileMode]`: The dialog will warn when a file exists.
- `ACCESS_RESOURCES = 0 [Access]`: The dialog only allows accessing files under the `Resource` path (`res://`).
- `ACCESS_USERDATA = 1 [Access]`: The dialog only allows accessing files under user data path (`user://`).
- `ACCESS_FILESYSTEM = 2 [Access]`: The dialog allows accessing files on the whole file system.
- `DISPLAY_THUMBNAILS = 0 [DisplayMode]` *(since 4.5)*: The dialog displays files as a grid of thumbnails. Use `thumbnail_size` to adjust their size.
- `DISPLAY_LIST = 1 [DisplayMode]` *(since 4.5)*: The dialog displays files as a list of filenames.
- `CUSTOMIZATION_HIDDEN_FILES = 0 [Customization]` *(since 4.5)*: If enabled, shows the toggle hidden files button.
- `CUSTOMIZATION_CREATE_FOLDER = 1 [Customization]` *(since 4.5)*: If enabled, shows the button for creating new directories (when using `FILE_MODE_OPEN_DIR`, `FILE_MODE_OPEN_ANY`, or `FILE_MODE_SAVE_FILE`).
- `CUSTOMIZATION_FILE_FILTER = 2 [Customization]` *(since 4.5)*: If enabled, shows the toggle file filter button.
- `CUSTOMIZATION_FILE_SORT = 3 [Customization]` *(since 4.5)*: If enabled, shows the file sorting options button.
- `CUSTOMIZATION_FAVORITES = 4 [Customization]` *(since 4.5)*: If enabled, shows the toggle favorite button and favorite list on the left side of the dialog.
- `CUSTOMIZATION_RECENT = 5 [Customization]` *(since 4.5)*: If enabled, shows the recent directories list on the left side of the dialog.
- `CUSTOMIZATION_LAYOUT = 6 [Customization]` *(since 4.5)*: If enabled, shows the layout switch buttons (list/thumbnails).
- `CUSTOMIZATION_OVERWRITE_WARNING = 7 [Customization]` *(since 4.6)*: If enabled, the `FileDialog` will warn the user before overwriting files in save mode.
- `CUSTOMIZATION_DELETE = 8 [Customization]` *(since 4.6)*: If enabled, the context menu will show the "Delete" option, which allows moving files and folders to trash.
- `CUSTOMIZATION_NAVIGATION_BUTTONS = 9 [Customization]` *(since 4.8)*: If enabled, shows the go back/forward buttons on the toolbar.
- `CUSTOMIZATION_DRIVE_SELECTOR = 10 [Customization]` *(since 4.8)*: If enabled, shows the drive select dropdown next to the current path.
- `CUSTOMIZATION_FILTERS = 11 [Customization]` *(since 4.8)*: If enabled, shows the file extension filter dropdown next to the file name.

## Removed (do NOT use, old AI training data may still suggest these)

- `ok_button_text: String = "Save"` (last seen in 4.4)
- `title: String = "Save a File"` (last seen in 4.7)

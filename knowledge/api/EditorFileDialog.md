# EditorFileDialog (Godot 4.8)

Inherits: `FileDialog`

A modified version of `FileDialog` used by the editor.

## Properties

- `disable_overwrite_warning: bool = false` **deprecated** Use `FileDialog.overwrite_warning_enabled` instead.: If `true`, the `EditorFileDialog` will not warn the user before overwriting files.

## Methods

- `add_side_menu(menu: Control, title: String = "") -> void` *(since 4.2)* **deprecated** This feature is no longer supported.: This method is kept for compatibility and does nothing. As an alternative, you can display another dialog after showing the file dialog.

## Removed (do NOT use, old AI training data may still suggest these)

- `ACCESS_FILESYSTEM = 2 [Access]` (last seen in 4.5)
- `ACCESS_RESOURCES = 0 [Access]` (last seen in 4.5)
- `ACCESS_USERDATA = 1 [Access]` (last seen in 4.5)
- `DISPLAY_LIST = 1 [DisplayMode]` (last seen in 4.5)
- `DISPLAY_THUMBNAILS = 0 [DisplayMode]` (last seen in 4.5)
- `FILE_MODE_OPEN_ANY = 3 [FileMode]` (last seen in 4.5)
- `FILE_MODE_OPEN_DIR = 2 [FileMode]` (last seen in 4.5)
- `FILE_MODE_OPEN_FILE = 0 [FileMode]` (last seen in 4.5)
- `FILE_MODE_OPEN_FILES = 1 [FileMode]` (last seen in 4.5)
- `FILE_MODE_SAVE_FILE = 4 [FileMode]` (last seen in 4.5)
- `access: int = 0` (last seen in 4.5)
- `add_filter(filter: String, description: String = "") -> void` (last seen in 4.5)
- `add_option(name: String, values: PackedStringArray, default_value_index: int) -> void` (last seen in 4.5)
- `clear_filename_filter() -> void` (last seen in 4.5)
- `clear_filters() -> void` (last seen in 4.5)
- `current_dir: String` (last seen in 4.5)
- `current_file: String` (last seen in 4.5)
- `current_path: String` (last seen in 4.5)
- `dialog_hide_on_ok: bool = false` (last seen in 4.5)
- `dir_selected(dir: String)` (last seen in 4.5)
- `display_mode: int = 0` (last seen in 4.5)
- `file_mode: int = 4` (last seen in 4.5)
- `file_selected(path: String)` (last seen in 4.5)
- `filename_filter_changed(filter: String)` (last seen in 4.5)
- `files_selected(paths: PackedStringArray)` (last seen in 4.5)
- `filters: PackedStringArray = PackedStringArray()` (last seen in 4.5)
- `get_filename_filter() -> String const` (last seen in 4.5)
- `get_line_edit() -> LineEdit` (last seen in 4.5)
- `get_option_default(option: int) -> int const` (last seen in 4.5)
- `get_option_name(option: int) -> String const` (last seen in 4.5)
- `get_option_values(option: int) -> PackedStringArray const` (last seen in 4.5)
- `get_selected_options() -> Dictionary const` (last seen in 4.5)
- `get_vbox() -> VBoxContainer` (last seen in 4.5)
- `invalidate() -> void` (last seen in 4.5)
- `option_count: int = 0` (last seen in 4.5)
- `popup_file_dialog() -> void` (last seen in 4.5)
- `set_filename_filter(filter: String) -> void` (last seen in 4.5)
- `set_option_default(option: int, default_value_index: int) -> void` (last seen in 4.5)
- `set_option_name(option: int, name: String) -> void` (last seen in 4.5)
- `set_option_values(option: int, values: PackedStringArray) -> void` (last seen in 4.5)
- `show_hidden_files: bool = false` (last seen in 4.5)
- `title: String = "Save a File"` (last seen in 4.5)

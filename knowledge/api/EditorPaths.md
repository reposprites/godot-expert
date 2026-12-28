# EditorPaths (Godot 4.8)

Inherits: `Object`

Editor-only singleton that returns paths to various OS-specific data folders and files.

## Methods

- `get_cache_dir() -> String const`: Returns the absolute path to the user's cache folder. This folder should be used for temporary data that can be removed safely whenever the editor is closed (such as generated resource thumbnails).
- `get_config_dir() -> String const`: Returns the absolute path to the user's configuration folder. This folder should be used for `persistent` user configuration files.
- `get_data_dir() -> String const`: Returns the absolute path to the user's data folder. This folder should be used for `persistent` user data files such as installed export templates.
- `get_project_settings_dir() -> String const`: Returns the relative path to the editor settings for this project. This is usually `"res://.godot/editor"`. Projects all have a unique subdirectory inside the settings path where project-specific editor settings are saved.
- `get_self_contained_file() -> String const`: Returns the absolute path to the self-contained file that makes the current Godot editor instance be considered as self-contained. Returns an empty string if the current Godot editor instance isn't self-contained. See also `is_self_contained`.
- `is_self_contained() -> bool const`: Returns `true` if the editor is marked as self-contained, `false` otherwise. When self-contained mode is enabled, user configuration, data and cache files are saved in an `editor_data/` folder next to the editor binary. This makes portable usage easier and ensures the Godot editor minimizes file writes outside its own folder. Self-contained mode is not available for exported projects.

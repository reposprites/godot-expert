# EditorFileSystemImportFormatSupportQuery (Godot 4.8)

Inherits: `RefCounted`

Used to query and configure import format support.

## Methods

- `_get_file_extensions() -> PackedStringArray virtual required const`: Return the file extensions supported.
- `_is_active() -> bool virtual required const`: Return whether this importer is active.
- `_query() -> bool virtual required const`: Query support. Return `false` if import must not continue.

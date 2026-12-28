# ZIPReader (Godot 4.8)

Inherits: `RefCounted`

Allows reading the content of a ZIP file.

## Methods

- `close() -> int`: Closes the underlying resources used by this instance.
- `file_exists(path: String, case_sensitive: bool = true) -> bool` *(since 4.2)*: Returns `true` if the file exists in the loaded zip archive.
- `get_compression_level(path: String, case_sensitive: bool = true) -> int` *(since 4.5)*: Returns the compression level of the file in the loaded zip archive. Returns `-1` if the file doesn't exist or any other error occurs. Must be called after `open`.
- `get_files() -> PackedStringArray`: Returns the list of names of all files in the loaded archive.
- `open(path: String) -> int`: Opens the zip archive at the given `path` and reads its file index.
- `read_file(path: String, case_sensitive: bool = true) -> PackedByteArray`: Loads the whole content of a file in the loaded zip archive into memory and returns it.

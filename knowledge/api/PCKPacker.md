# PCKPacker (Godot 4.8)

Inherits: `RefCounted`

Creates packages that can be loaded into a running project.

## Methods

- `add_file(target_path: String, source_path: String, encrypt: bool = false) -> int`: Adds the `source_path` file to the current PCK package at the `target_path` internal path. The `res://` prefix for `target_path` is optional and stripped internally. File content is immediately written to the PCK.
- `add_file_from_buffer(target_path: String, data: PackedByteArray, encrypt: bool = false) -> int` *(since 4.7)*: Adds the `data` to the current PCK package at the `target_path` internal path. The `res://` prefix for `target_path` is optional and stripped internally. File content is immediately written to the PCK.
- `add_file_removal(target_path: String) -> int` *(since 4.4)*: Registers a file removal of the `target_path` internal path to the PCK. This is mainly used for patches. If the file at this path has been loaded from a previous PCK, it will be removed. The `res://` prefix for `target_path` is optional and stripped internally.
- `flush(verbose: bool = false) -> int`: Writes the file directory and closes the PCK. If `verbose` is `true`, a list of files added will be printed to the console for easier debugging.
- `pck_start(pck_path: String, alignment: int = 32, key: String = "0000000000000000000000000000000000000000000000000000000000000000", encrypt_directory: bool = false) -> int`: Creates a new PCK file at the file path `pck_path`. The `.pck` file extension isn't added automatically, so it should be part of `pck_path` (even though it's not required).

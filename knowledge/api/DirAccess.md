# DirAccess (Godot 4.8)

Inherits: `RefCounted`

Provides methods for managing directories and their content.

## Properties

- `include_hidden: bool`: If `true`, hidden files are included when navigating the directory.
- `include_navigational: bool`: If `true`, `.` and `..` are included when navigating the directory.

## Methods

- `change_dir(to_dir: String) -> int`: Changes the currently opened directory to the one passed as an argument. The argument can be relative to the current directory (e.g. `newdir` or `../newdir`), or an absolute path (e.g. `/tmp/newdir` or `res://somedir/newdir`).
- `copy(from: String, to: String, chmod_flags: int = -1) -> int`: Copies the `from` file to the `to` destination. Both arguments should be paths to files, either relative or absolute. If the destination file exists and is not access-protected, it will be overwritten.
- `copy_absolute(from: String, to: String, chmod_flags: int = -1) -> int static`: Static version of `copy`. Supports only absolute paths.
- `create_link(source: String, target: String) -> int` *(since 4.3)*: Creates symbolic link between files or folders.
- `create_temp(prefix: String = "", keep: bool = false) -> DirAccess static` *(since 4.4)*: Creates a temporary directory. This directory will be freed when the returned `DirAccess` is freed.
- `current_is_dir() -> bool const`: Returns whether the current item processed with the last `get_next` call is a directory (`.` and `..` are considered directories).
- `dir_exists(path: String) -> bool`: Returns whether the target directory exists. The argument can be relative to the current directory, or an absolute path.
- `dir_exists_absolute(path: String) -> bool static`: Static version of `dir_exists`. Supports only absolute paths.
- `file_exists(path: String) -> bool`: Returns whether the target file exists. The argument can be relative to the current directory, or an absolute path.
- `get_current_dir(include_drive: bool = true) -> String const`: Returns the absolute path to the currently opened directory (e.g. `res://folder` or `C:\tmp\folder`).
- `get_current_drive() -> int`: Returns the currently opened directory's drive index. See `get_drive_name` to convert returned index to the name of the drive.
- `get_directories() -> PackedStringArray`: Returns a `PackedStringArray` containing filenames of the directory contents, excluding files. The array is sorted alphabetically.
- `get_directories_at(path: String) -> PackedStringArray static`: Returns a `PackedStringArray` containing filenames of the directory contents, excluding files, at the given `path`. The array is sorted alphabetically.
- `get_drive_count() -> int static`: On Windows, returns the number of drives (partitions) mounted on the current filesystem.
- `get_drive_label(idx: int) -> String static` *(since 4.7)*: On Windows, returns the label of the drive (partition) passed as an argument.
- `get_drive_name(idx: int) -> String static`: On Windows, returns the name of the drive (partition) passed as an argument (e.g. `C:`).
- `get_files() -> PackedStringArray`: Returns a `PackedStringArray` containing filenames of the directory contents, excluding directories. The array is sorted alphabetically.
- `get_files_at(path: String) -> PackedStringArray static`: Returns a `PackedStringArray` containing filenames of the directory contents, excluding directories, at the given `path`. The array is sorted alphabetically.
- `get_filesystem_type() -> String const` *(since 4.5)*: Returns file system type name of the current directory's disk. Returned values are uppercase strings like `NTFS`, `FAT32`, `EXFAT`, `APFS`, `EXT4`, `BTRFS`, and so on.
- `get_next() -> String`: Returns the next element (file or directory) in the current directory.
- `get_open_error() -> int static`: Returns the result of the last `open` call in the current thread.
- `get_space_left() -> int`: Returns the available space on the current directory's disk, in bytes. Returns `0` if the platform-specific method to query the available space fails.
- `is_bundle(path: String) -> bool const` *(since 4.4)*: Returns `true` if the directory is a macOS bundle.
- `is_case_sensitive(path: String) -> bool const` *(since 4.2)*: Returns `true` if the file system or directory use case sensitive file names.
- `is_equivalent(path_a: String, path_b: String) -> bool const` *(since 4.5)*: Returns `true` if paths `path_a` and `path_b` resolve to the same file system object. Returns `false` otherwise, even if the files are bit-for-bit identical (e.g., identical copies of the file that are not symbolic links).
- `is_link(path: String) -> bool` *(since 4.3)*: Returns `true` if the file or directory is a symbolic link, directory junction, or other reparse point.
- `list_dir_begin() -> int`: Initializes the stream used to list all files and directories using the `get_next` function, closing the currently opened stream if needed. Once the stream has been processed, it should typically be closed with `list_dir_end`.
- `list_dir_end() -> void`: Closes the current stream opened with `list_dir_begin` (whether it has been fully processed with `get_next` does not matter).
- `make_dir(path: String) -> int`: Creates a directory. The argument can be relative to the current directory, or an absolute path. The target directory should be placed in an already existing directory (to create the full path recursively, see `make_dir_recursive`).
- `make_dir_absolute(path: String) -> int static`: Static version of `make_dir`. Supports only absolute paths.
- `make_dir_recursive(path: String) -> int`: Creates a target directory and all necessary intermediate directories in its path, by calling `make_dir` recursively. The argument can be relative to the current directory, or an absolute path.
- `make_dir_recursive_absolute(path: String) -> int static`: Static version of `make_dir_recursive`. Supports only absolute paths.
- `open(path: String) -> DirAccess static`: Creates a new `DirAccess` object and opens an existing directory of the filesystem. The `path` argument can be within the project tree (`res://folder`), the user directory (`user://folder`) or an absolute path of the user filesystem (e.g. `/tmp/folder` or `C:\tmp\folder`).
- `read_link(path: String) -> String` *(since 4.3)*: Returns target of the symbolic link.
- `remove(path: String) -> int`: Permanently deletes the target file or an empty directory. The argument can be relative to the current directory, or an absolute path. If the target directory is not empty, the operation will fail.
- `remove_absolute(path: String) -> int static`: Static version of `remove`. Supports only absolute paths.
- `rename(from: String, to: String) -> int`: Renames (move) the `from` file or directory to the `to` destination. Both arguments should be paths to files or directories, either relative or absolute. If the destination file or directory exists and is not access-protected, it will be overwritten.
- `rename_absolute(from: String, to: String) -> int static`: Static version of `rename`. Supports only absolute paths.

# ResourceFormatSaver (Godot 4.8)

Inherits: `RefCounted`

Saves a specific resource type to a file.

## Methods

- `_get_recognized_extensions(resource: Resource) -> PackedStringArray virtual const`: Returns the list of extensions available for saving the resource object, provided it is recognized (see `_recognize`).
- `_recognize(resource: Resource) -> bool virtual const`: Returns whether the given resource object can be saved by this saver.
- `_recognize_path(resource: Resource, path: String) -> bool virtual const`: Returns `true` if this saver handles a given save path and `false` otherwise.
- `_save(resource: Resource, path: String, flags: int) -> int virtual`: Saves the given resource object to a file at the target `path`. `flags` is a bitmask composed with `ResourceSaver.SaverFlags` constants.
- `_set_uid(path: String, uid: int) -> int virtual`: Sets a new UID for the resource at the given `path`. Returns `OK` on success, or an `Error` constant in case of failure.

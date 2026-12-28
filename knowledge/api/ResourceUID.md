# ResourceUID (Godot 4.8)

Inherits: `Object`

A singleton that manages the unique identifiers of all resources within a project.

## Methods

- `add_id(id: int, path: String) -> void`: Adds a new UID value which is mapped to the given resource path.
- `create_id() -> int`: Generates a random resource UID which is guaranteed to be unique within the list of currently loaded UIDs.
- `create_id_for_path(path: String) -> int` *(since 4.5)*: Like `create_id`, but the UID is seeded with the provided `path` and project name. UIDs generated for that path will be always the same within the current project.
- `ensure_path(path_or_uid: String) -> String static` *(since 4.5)*: Returns a path, converting `path_or_uid` if necessary. Fails and returns an empty string if an invalid UID is provided.
- `get_id_path(id: int) -> String const`: Returns the path that the given UID value refers to.
- `has_id(id: int) -> bool const`: Returns whether the given UID value is known to the cache.
- `id_to_text(id: int) -> String const`: Converts the given UID to a `uid://` string value.
- `path_to_uid(path: String) -> String static` *(since 4.5)*: Converts the provided resource `path` to a UID. Returns the unchanged path if it has no associated UID.
- `remove_id(id: int) -> void`: Removes a loaded UID value from the cache.
- `set_id(id: int, path: String) -> void`: Updates the resource path of an existing UID.
- `text_to_id(text_id: String) -> int const`: Extracts the UID value from the given `uid://` string.
- `uid_to_path(uid: String) -> String static` *(since 4.5)*: Converts the provided `uid` to a path. Prints an error if the UID is invalid.

## Constants

- `INVALID_ID = -1`: The value to use for an invalid UID, for example if the resource could not be loaded.

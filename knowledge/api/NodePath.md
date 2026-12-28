# NodePath (Godot 4.8)


A pre-parsed scene tree path.

## Methods

- `get_as_property_path() -> NodePath const`: Returns a copy of this node path with a colon character (`:`) prefixed, transforming it to a pure property path with no node names (relative to the current node).
- `get_concatenated_names() -> StringName const`: Returns all node names concatenated with a slash character (`/`) as a single `StringName`.
- `get_concatenated_subnames() -> StringName const`: Returns all property subnames concatenated with a colon character (`:`) as a single `StringName`.
- `get_name(idx: int) -> StringName const`: Returns the node name indicated by `idx`, starting from 0. If `idx` is out of bounds, an error is generated. See also `get_subname_count` and `get_name_count`.
- `get_name_count() -> int const`: Returns the number of node names in the path. Property subnames are not included.
- `get_subname(idx: int) -> StringName const`: Returns the property name indicated by `idx`, starting from 0. If `idx` is out of bounds, an error is generated. See also `get_subname_count`.
- `get_subname_count() -> int const`: Returns the number of property names ("subnames") in the path. Each subname in the node path is listed after a colon character (`:`).
- `hash() -> int const`: Returns the 32-bit hash value representing the node path's contents.
- `is_absolute() -> bool const`: Returns `true` if the node path is absolute. Unlike a relative path, an absolute path is represented by a leading slash character (`/`) and always begins from the `SceneTree`. It can be used to reliably access nodes from the root node (e.g. `"/root/Global"` if an autoload named "Global" exists).
- `is_empty() -> bool const`: Returns `true` if the node path has been constructed from an empty `String` (`""`).
- `slice(begin: int, end: int = 2147483647) -> NodePath const` *(since 4.3)*: Returns the slice of the `NodePath`, from `begin` (inclusive) to `end` (exclusive), as a new `NodePath`.

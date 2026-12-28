# RegEx (Godot 4.8)

Inherits: `RefCounted`

Class for searching text for patterns using regular expressions.

## Methods

- `clear() -> void`: This method resets the state of the object, as if it was freshly created. Namely, it unassigns the regular expression of this object.
- `compile(pattern: String, show_error: bool = true) -> int`: Compiles and assign the search pattern to use. Returns `OK` if the compilation is successful. If compilation fails, returns `FAILED` and when `show_error` is `true`, details are printed to standard output.
- `create_from_string(pattern: String, show_error: bool = true) -> RegEx static`: Creates and compiles a new `RegEx` object. See also `compile`.
- `get_group_count() -> int const`: Returns the number of capturing groups in compiled pattern.
- `get_names() -> PackedStringArray const`: Returns an array of names of named capturing groups in the compiled pattern. They are ordered by appearance.
- `get_pattern() -> String const`: Returns the original search pattern that was compiled.
- `is_valid() -> bool const`: Returns whether this object has a valid search pattern assigned.
- `search(subject: String, offset: int = 0, end: int = -1) -> RegExMatch const`: Searches the text for the compiled pattern. Returns a `RegExMatch` container of the first matching result if found, otherwise `null`.
- `search_all(subject: String, offset: int = 0, end: int = -1) -> RegExMatch[] const`: Searches the text for the compiled pattern. Returns an array of `RegExMatch` containers for each non-overlapping result. If no results were found, an empty array is returned instead.
- `sub(subject: String, replacement: String, all: bool = false, offset: int = 0, end: int = -1) -> String const`: Searches the text for the compiled pattern and replaces it with the specified string. Escapes and backreferences such as `$1` and `$name` are expanded and resolved. By default, only the first instance is replaced, but it can be changed for all instances (global replacement).

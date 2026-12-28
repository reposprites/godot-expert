# RegExMatch (Godot 4.8)

Inherits: `RefCounted`

Contains the results of a `RegEx` search.

## Properties

- `names: Dictionary = {}`: A dictionary of named groups and its corresponding group number. Only groups that were matched are included. If multiple groups have the same name, that name would refer to the first matching one.
- `strings: PackedStringArray = PackedStringArray()`: An `Array` of the match and its capturing groups.
- `subject: String = ""`: The source string used with the search pattern to find this matching result.

## Methods

- `get_end(name: Variant = 0) -> int const`: Returns the end position of the match within the source string. The end position of capturing groups can be retrieved by providing its group number as an integer or its string name (if it's a named group). The default value of 0 refers to the whole pattern.
- `get_group_count() -> int const`: Returns the number of capturing groups.
- `get_start(name: Variant = 0) -> int const`: Returns the starting position of the match within the source string. The starting position of capturing groups can be retrieved by providing its group number as an integer or its string name (if it's a named group). The default value of 0 refers to the whole pattern.
- `get_string(name: Variant = 0) -> String const`: Returns the substring of the match from the source string. Capturing groups can be retrieved by providing its group number as an integer or its string name (if it's a named group). The default value of 0 refers to the whole pattern.

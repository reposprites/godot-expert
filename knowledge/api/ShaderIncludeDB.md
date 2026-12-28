# ShaderIncludeDB (Godot 4.8)

Inherits: `Object`
New in 4.4

Internal database of built in shader include files.

## Methods

- `get_built_in_include_file(filename: String) -> String static`: Returns the code for the built-in shader fragment. You can also access this in your shader code through `#include "filename"`.
- `has_built_in_include_file(filename: String) -> bool static`: Returns `true` if an include file with this name exists.
- `list_built_in_include_files() -> PackedStringArray static`: Returns a list of built-in include files that are currently registered.

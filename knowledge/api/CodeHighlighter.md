# CodeHighlighter (Godot 4.8)

Inherits: `SyntaxHighlighter`

A syntax highlighter intended for code.

## Properties

- `color_regions: Dictionary = {}`: Sets the color regions. All existing regions will be removed. The `Dictionary` key is the region start and end key, separated by a space. The value is the region color.
- `function_color: Color = Color(0, 0, 0, 1)`: Sets color for functions. A function is a non-keyword string followed by a '('.
- `keyword_colors: Dictionary = {}`: Sets the keyword colors. All existing keywords will be removed. The `Dictionary` key is the keyword. The value is the keyword color.
- `member_keyword_colors: Dictionary = {}`: Sets the member keyword colors. All existing member keyword will be removed. The `Dictionary` key is the member keyword. The value is the member keyword color.
- `member_variable_color: Color = Color(0, 0, 0, 1)`: Sets color for member variables. A member variable is non-keyword, non-function string proceeded with a '.'.
- `number_color: Color = Color(0, 0, 0, 1)`: Sets the color for numbers.
- `symbol_color: Color = Color(0, 0, 0, 1)`: Sets the color for symbols.

## Methods

- `add_color_region(start_key: String, end_key: String, color: Color, line_only: bool = false) -> void`: Adds a color region (such as for comments or strings) from `start_key` to `end_key`. Both keys should be symbols, and `start_key` must not be shared with other delimiters.
- `add_keyword_color(keyword: String, color: Color) -> void`: Sets the color for a keyword.
- `add_member_keyword_color(member_keyword: String, color: Color) -> void`: Sets the color for a member keyword.
- `clear_color_regions() -> void`: Removes all color regions.
- `clear_keyword_colors() -> void`: Removes all keywords.
- `clear_member_keyword_colors() -> void`: Removes all member keywords.
- `get_keyword_color(keyword: String) -> Color const`: Returns the color for a keyword.
- `get_member_keyword_color(member_keyword: String) -> Color const`: Returns the color for a member keyword.
- `has_color_region(start_key: String) -> bool const`: Returns `true` if the start key exists, else `false`.
- `has_keyword_color(keyword: String) -> bool const`: Returns `true` if the keyword exists, else `false`.
- `has_member_keyword_color(member_keyword: String) -> bool const`: Returns `true` if the member keyword exists, else `false`.
- `remove_color_region(start_key: String) -> void`: Removes the color region that uses that start key.
- `remove_keyword_color(keyword: String) -> void`: Removes the keyword.
- `remove_member_keyword_color(member_keyword: String) -> void`: Removes the member keyword.

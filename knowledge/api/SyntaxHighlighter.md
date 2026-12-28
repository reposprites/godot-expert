# SyntaxHighlighter (Godot 4.8)

Inherits: `Resource`

Base class for syntax highlighters. Provides syntax highlighting data to a `TextEdit`.

## Methods

- `_clear_highlighting_cache() -> void virtual`: Virtual method which can be overridden to clear any local caches.
- `_get_line_syntax_highlighting(line: int) -> Dictionary virtual const`: Virtual method which can be overridden to return syntax highlighting data.
- `_update_cache() -> void virtual`: Virtual method which can be overridden to update any local caches.
- `clear_highlighting_cache() -> void`: Clears all cached syntax highlighting data.
- `get_line_syntax_highlighting(line: int) -> Dictionary`: Returns the syntax highlighting data for the line at index `line`. If the line is not cached, calls `_get_line_syntax_highlighting` first to calculate the data.
- `get_text_edit() -> TextEdit const`: Returns the associated `TextEdit` node.
- `update_cache() -> void`: Clears then updates the `SyntaxHighlighter` caches. Override `_update_cache` for a callback.

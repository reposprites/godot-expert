# EditorSyntaxHighlighter (Godot 4.8)

Inherits: `SyntaxHighlighter`

Base class for `SyntaxHighlighter` used by the `ScriptEditor`.

## Methods

- `_create() -> EditorSyntaxHighlighter virtual const` *(since 4.5)*: Virtual method which creates a new instance of the syntax highlighter.
- `_get_name() -> String virtual const`: Virtual method which can be overridden to return the syntax highlighter name.
- `_get_supported_languages() -> PackedStringArray virtual const`: Virtual method which can be overridden to return the supported language names.

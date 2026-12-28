# EditorTranslationParserPlugin (Godot 4.8)

Inherits: `RefCounted`

Plugin for adding custom parsers to extract strings that are to be translated from custom files (.csv, .json etc.).

## Methods

- `_customize_strings(strings: PackedStringArray[]) -> PackedStringArray[] virtual const` *(since 4.7)*: Called after parsing all files. You can modify the `strings` array to add or remove entries from the final list of strings, then return it after modifications. Each entry is a `PackedStringArray` like explained in the `EditorTranslationParserPlugin`'s description.
- `_get_recognized_extensions() -> PackedStringArray virtual const`: Gets the list of file extensions to associate with this parser, e.g. `["csv"]`.
- `_parse_file(path: String) -> PackedStringArray[] virtual`: Override this method to define a custom parsing logic to extract the translatable strings.

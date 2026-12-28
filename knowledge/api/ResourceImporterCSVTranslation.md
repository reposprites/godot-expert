# ResourceImporterCSVTranslation (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports comma-separated values as `Translation`s.

## Properties

- `compress: int = 1`: - `Disabled`: Creates a `Translation`.
- `delimiter: int = 0`: The delimiter to use in the CSV file. The default value matches the common CSV convention. Tab-separated values are sometimes called TSV files.
- `unescape_keys: bool = false` *(since 4.6)*: If `true`, message keys in the CSV file are unescaped using `String.c_unescape` during the import process.
- `unescape_translations: bool = true` *(since 4.6)*: If `true`, message translations in the CSV file are unescaped using `String.c_unescape` during the import process.

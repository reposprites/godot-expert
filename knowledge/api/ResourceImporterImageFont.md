# ResourceImporterImageFont (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports a bitmap font where all glyphs have the same width and height.

## Properties

- `ascent: int = 0` *(since 4.3)*: Font ascent (number of pixels above the baseline). If set to `0`, half of the character height is used.
- `character_margin: Rect2i = Rect2i(0, 0, 0, 0)`: Margin applied around every imported glyph. If your font image contains guides (in the form of lines between glyphs) or if spacing between characters appears incorrect, try adjusting `character_margin`.
- `character_ranges: PackedStringArray = PackedStringArray()`: The character ranges to import from the font image. This is an array that maps each position on the image (in tile coordinates, not pixels). The font atlas is traversed from left to right and top to bottom. Characters can be specified with decimal numbers (126), hexadecimal numbers (`0x007e` or `U+007e`), or between single quotes (`'~'`). Ranges can be specified with a hyphen between characters.
- `columns: int = 1`: Number of columns in the font image. See also `rows`.
- `compress: bool = true`: If `true`, uses lossless compression for the resulting font.
- `descent: int = 0` *(since 4.3)*: Font descent (number of pixels below the baseline). If set to `0`, half of the character height is used.
- `fallbacks: Array = []`: List of font fallbacks to use if a glyph isn't found in this bitmap font. Fonts at the beginning of the array are attempted first.
- `image_margin: Rect2i = Rect2i(0, 0, 0, 0)`: Margin to cut on the sides of the entire image. This can be used to cut parts of the image that contain attribution information or similar.
- `kerning_pairs: PackedStringArray = PackedStringArray()` *(since 4.3)*: Kerning pairs for the font. Kerning pair adjust the spacing between two characters.
- `rows: int = 1`: Number of rows in the font image. See also `columns`.
- `scaling_mode: int = 2`: Font scaling mode.

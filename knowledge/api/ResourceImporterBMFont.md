# ResourceImporterBMFont (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports a bitmap font in the BMFont (`.fnt`) format.

## Properties

- `compress: bool = true`: If `true`, uses lossless compression for the resulting font.
- `fallbacks: Array = []`: List of font fallbacks to use if a glyph isn't found in this bitmap font. Fonts at the beginning of the array are attempted first.
- `scaling_mode: int = 2`: Font scaling mode.

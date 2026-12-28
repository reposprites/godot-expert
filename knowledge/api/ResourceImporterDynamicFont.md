# ResourceImporterDynamicFont (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports a TTF, TTC, OTF, OTC, WOFF or WOFF2 font file for font rendering that adapts to any size.

## Properties

- `allow_system_fallback: bool = true`: If `true`, automatically use system fonts as a fallback if a glyph isn't found in this dynamic font. This makes supporting CJK characters or emoji more straightforward, as you don't need to include a CJK/emoji font in your project. See also `fallbacks`.
- `antialiasing: int = 1`: The font antialiasing method to use.
- `compress: bool = true`: If `true`, uses lossless compression for the resulting font.
- `disable_embedded_bitmaps: bool = true` *(since 4.3)*: If set to `true`, embedded font bitmap loading is disabled (bitmap-only and color fonts ignore this property).
- `fallbacks: Array = []`: List of font fallbacks to use if a glyph isn't found in this dynamic font. Fonts at the beginning of the array are attempted first, but fallback fonts that don't support the glyph's language and script are attempted last (see `language_support` and `script_support`). See also `allow_system_fallback`.
- `force_autohinter: bool = false`: If `true`, forces generation of hinting data for the font using `FreeType`'s autohinter. This will make `hinting` effective with fonts that don't include hinting data.
- `generate_mipmaps: bool = false`: If `true`, this font will have mipmaps generated. This prevents text from looking grainy when a `Control` is scaled down, or when a `Label3D` is viewed from a long distance (if `Label3D.texture_filter` is set to a mode that displays mipmaps).
- `hinting: int = 3`: The hinting mode to use. This controls how aggressively glyph edges should be snapped to pixels when rasterizing the font. Depending on personal preference, you may prefer using one hinting mode over the other. Hinting modes other than `None` are only effective if the font contains hinting data (see `force_autohinter`).
- `keep_rounding_remainders: bool = true` *(since 4.4)*: If set to `true`, when aligning glyphs to the pixel boundaries rounding remainders are accumulated to ensure more uniform glyph distribution. This setting has no effect if subpixel positioning is enabled.
- `language_support: Dictionary = {}`: Override the list of languages supported by this font. If left empty, this is supplied by the font metadata. There is usually no need to change this. See also `script_support`.
- `modulate_color_glyphs: bool = false` *(since 4.5)*: If set to `true`, color modulation is applied when drawing colored glyphs, otherwise it's applied to the monochrome glyphs only.
- `msdf_pixel_range: int = 8`: The width of the range around the shape between the minimum and maximum representable signed distance. If using font outlines, `msdf_pixel_range` must be set to at least `twice` the size of the largest font outline. The default `msdf_pixel_range` value of `8` allows outline sizes up to `4` to look correct.
- `msdf_size: int = 48`: Source font size used to generate MSDF textures. Higher values allow for more precision, but are slower to render and require more memory. Only increase this value if you notice a visible lack of precision in glyph rendering. Only effective if `multichannel_signed_distance_field` is `true`.
- `multichannel_signed_distance_field: bool = false`: If set to `true`, the font will use multichannel signed distance field (MSDF) for crisp rendering at any size. Since this approach does not rely on rasterizing the font every time its size changes, this allows for resizing the font in real-time without any performance penalty. Text will also not look grainy for `Control`s that are scaled down (or for `Label3D`s viewed from a long distance).
- `opentype_features: Dictionary = {}`: The OpenType features to enable, disable or set a value for this font. This can be used to enable optional features provided by the font, such as ligatures or alternative glyphs. The list of supported OpenType features varies on a per-font basis.
- `oversampling: float = 0.0`: If set to a positive value, overrides the oversampling factor of the viewport this font is used in. See `Viewport.oversampling`. This value doesn't override the `oversampling` parameter of `draw_*` methods.
- `preload: Array = []`: The glyph ranges to prerender. This can avoid stuttering during gameplay when new characters need to be rendered, especially if `subpixel_positioning` is enabled. The downside of using preloading is that initial project load times will increase, as well as memory usage.
- `script_support: Dictionary = {}`: Override the list of language scripts supported by this font. If left empty, this is supplied by the font metadata. There is usually no need to change this. See also `language_support`.
- `subpixel_positioning: int = 4`: Subpixel positioning improves font rendering appearance, especially at smaller font sizes. The downside is that it takes more time to initially render the font, which can cause stuttering during gameplay, especially if used with large font sizes. This should be set to `Disabled` for fonts with a pixel art appearance.

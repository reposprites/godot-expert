# SystemFont (Godot 4.8)

Inherits: `Font`

A font loaded from a system font. Falls back to a default theme font if not implemented on the host OS.

## Properties

- `allow_system_fallback: bool = true`: If set to `true`, system fonts can be automatically used as fallbacks.
- `antialiasing: int = 1`: Font anti-aliasing mode.
- `disable_embedded_bitmaps: bool = true` *(since 4.3)*: If set to `true`, embedded font bitmap loading is disabled (bitmap-only and color fonts ignore this property).
- `font_italic: bool = false`: If set to `true`, italic or oblique font is preferred.
- `font_names: PackedStringArray = PackedStringArray()`: Array of font family names to search, first matching font found is used.
- `font_stretch: int = 100`: Preferred font stretch amount, compared to a normal width. A percentage value between `50%` and `200%`.
- `font_weight: int = 400`: Preferred weight (boldness) of the font. A value in the `100...999` range, normal font weight is `400`, bold font weight is `700`.
- `force_autohinter: bool = false`: If set to `true`, auto-hinting is supported and preferred over font built-in hinting.
- `generate_mipmaps: bool = false`: If set to `true`, generate mipmaps for the font textures.
- `hinting: int = 1`: Font hinting mode.
- `keep_rounding_remainders: bool = true` *(since 4.4)*: If set to `true`, when aligning glyphs to the pixel boundaries rounding remainders are accumulated to ensure more uniform glyph distribution. This setting has no effect if subpixel positioning is enabled.
- `modulate_color_glyphs: bool = false` *(since 4.5)*: If set to `true`, color modulation is applied when drawing colored glyphs, otherwise it's applied to the monochrome glyphs only.
- `msdf_pixel_range: int = 16`: The width of the range around the shape between the minimum and maximum representable signed distance. If using font outlines, `msdf_pixel_range` must be set to at least `twice` the size of the largest font outline. The default `msdf_pixel_range` value of `16` allows outline sizes up to `8` to look correct.
- `msdf_size: int = 48`: Source font size used to generate MSDF textures. Higher values allow for more precision, but are slower to render and require more memory. Only increase this value if you notice a visible lack of precision in glyph rendering.
- `multichannel_signed_distance_field: bool = false`: If set to `true`, glyphs of all sizes are rendered using single multichannel signed distance field generated from the dynamic font vector data.
- `oversampling: float = 0.0`: If set to a positive value, overrides the oversampling factor of the viewport this font is used in. See `Viewport.oversampling`. This value doesn't override the `oversampling` parameter of `draw_*` methods.
- `subpixel_positioning: int = 1`: Font glyph subpixel positioning mode. Subpixel positioning provides shaper text and better kerning for smaller font sizes, at the cost of memory usage and font rasterization speed. Use `TextServer.SUBPIXEL_POSITIONING_AUTO` to automatically enable it based on the font size.

## Removed (do NOT use, old AI training data may still suggest these)

- `fallbacks: Font[] = []` (last seen in 4.1)

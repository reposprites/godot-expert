# ResourceImporterTexture (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports an image for use in 2D or 3D rendering.

## Properties

- `compress/channel_pack: int = 0`: Controls how color channels should be used in the imported texture.
- `compress/hdr_compression: int = 1`: Controls how VRAM compression should be performed for HDR images.
- `compress/high_quality: bool = false`: If `true`, uses BPTC compression on desktop platforms and ASTC compression on mobile platforms. When using BPTC, BC7 is used for SDR textures and BC6H is used for HDR textures.
- `compress/high_quality_mode: int = 0` *(since 4.8)*: Controls the priorities of the VRAM compression when `compress/high_quality` is enabled.
- `compress/lossy_quality: float = 0.7`: The quality to use when using the `Lossy` compression mode. Higher values result in better quality, at the cost of larger file sizes. Lossy quality does not affect memory usage of the imported texture, only its file size on disk.
- `compress/mode: int = 0`: The compression mode to use. Each compression mode provides a different tradeoff:
- `compress/normal_map: int = 0`: When using a texture as normal map, only the red and green channels are required. Given regular texture compression algorithms produce artifacts that don't look that nice in normal maps, the RGTC compression format is the best fit for this data. Forcing this option to Enable will make Godot import the image as RGTC compressed. By default, it's set to Detect. This means that if the texture is ever detected to be used as a normal map, it will be changed to Enable and reimported automatically.
- `compress/rdo_quality_loss: float = 0.0` *(since 4.5)*: If greater than or equal to `0.01`, enables Rate-Distortion Optimization (RDO) to reduce file size. Higher values result in smaller file sizes but lower quality.
- `compress/uastc_level: int = 0` *(since 4.5)*: The UASTC encoding level. Higher values result in better quality but make encoding times longer.
- `detect_3d/compress_to: int = 1`: This changes the `compress/mode` option that is used when a texture is detected as being used in 3D.
- `editor/convert_colors_with_editor_theme: bool = false`: If `true`, converts the imported image's colors to match `EditorSettings.interface/theme/icon_and_font_color`. This assumes the image uses the exact same colors as `Godot's own color palette for editor icons`, with the source file designed for a dark editor theme. This should be enabled for editor plugin icons and custom class icons, but should be left disabled otherwise.
- `editor/scale_with_editor_scale: bool = false`: If `true`, scales the imported image to match `EditorSettings.interface/editor/appearance/custom_display_scale`. This should be enabled for editor plugin icons and custom class icons, but should be left disabled otherwise.
- `mipmaps/alpha_test_threshold: float = 0.5` *(since 4.8)*: The alpha threshold used when preserving alpha test coverage across mipmap levels. The coverage is measured at mipmap 0 using the setting and the lower mipmaps are adjusted to match that coverage. Higher values preserve more detail, lower values create softer edges. Note that this threshold is independent from the `Alpha Scissor Threshold` set on the material and they both may need to be tuned for optimal results.
- `mipmaps/generate: bool = false`: If `true`, smaller versions of the texture are generated on import. For example, a 64×64 texture will generate 6 mipmaps (32×32, 16×16, 8×8, 4×4, 2×2, 1×1). This has several benefits:
- `mipmaps/limit: int = -1`: Unimplemented. This currently has no effect when changed.
- `mipmaps/preserve_alpha_test_coverage: bool = false` *(since 4.8)*: If `true`, automatically adjusts alpha values to maintain consistent coverage when alpha testing is used. This is especially useful for hair, foliage, or other alpha-tested materials, as it prevents fading or popping artifacts across mipmap levels (LODs). This option is intended for color textures and clamps the alpha channel in the 0.0 - 1.0 range.
- `process/channel_remap/alpha: int = 3` *(since 4.5)*: Specifies the data source of the output image's alpha channel.
- `process/channel_remap/blue: int = 2` *(since 4.5)*: Specifies the data source of the output image's blue channel.
- `process/channel_remap/green: int = 1` *(since 4.5)*: Specifies the data source of the output image's green channel.
- `process/channel_remap/red: int = 0` *(since 4.5)*: Specifies the data source of the output image's red channel.
- `process/fix_alpha_border: bool = true`: If `true`, puts pixels of the same surrounding color in transition from transparent to opaque areas. For textures displayed with bilinear filtering, this helps to reduce the outline effect when exporting images from an image editor.
- `process/hdr_as_srgb: bool = false`: Some HDR images you can find online may be broken and contain data that is encoded using the nonlinear sRGB transfer function (instead of using linear encoding). It is advised not to use those files. If you absolutely have to, enabling `process/hdr_as_srgb` will make them look correct.
- `process/hdr_clamp_exposure: bool = false`: If `true`, clamps exposure in the imported high dynamic range images using a smart clamping formula (without introducing `visible` clipping).
- `process/normal_map_invert_y: bool = false` **deprecated** The same result can be achieved by setting `process/channel_remap/green` to `Green Inverted`.: If `true`, convert the normal map from Y- (DirectX-style) to Y+ (OpenGL-style) by inverting its green color channel. This is the normal map convention expected by Godot.
- `process/premult_alpha: bool = false`: An alternative to fixing darkened borders with `process/fix_alpha_border` is to use premultiplied alpha. By enabling this option, the texture will be converted to this format. A premultiplied alpha texture requires specific materials to be displayed correctly:
- `process/size_limit: int = 0`: If set to a value greater than `0`, the size of the texture is limited on import to a value smaller than or equal to the value specified here. For non-square textures, the size limit affects the longer dimension, with the shorter dimension scaled to preserve aspect ratio. Resizing is performed using cubic interpolation.
- `roughness/mode: int = 0`: The color channel to consider as a roughness map in this texture. Only effective if `roughness/src_normal` is not empty.
- `roughness/src_normal: String = ""`: The path to the texture to consider as a normal map for roughness filtering on import. Specifying this can help decrease specular aliasing slightly in 3D.
- `svg/scale: float = 1.0`: The scale the SVG should be rendered at, with `1.0` being the original design size. Higher values result in a larger image. Note that unlike font oversampling, this affects the size the SVG is rendered at in 2D. See also `editor/scale_with_editor_scale`.

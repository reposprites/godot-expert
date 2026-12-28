# ResourceImporterLayeredTexture (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports a 3-dimensional texture (`Texture3D`), a `Texture2DArray`, a `Cubemap` or a `CubemapArray`.

## Properties

- `compress/channel_pack: int = 0`: Controls how color channels should be used in the imported texture.
- `compress/hdr_compression: int = 1`: Controls how VRAM compression should be performed for HDR images.
- `compress/high_quality: bool = false`: If `true`, uses BPTC compression on desktop platforms and ASTC compression on mobile platforms. When using BPTC, BC7 is used for SDR textures and BC6H is used for HDR textures.
- `compress/high_quality_mode: int = 0` *(since 4.8)*: Controls the priorities of the VRAM compression when `compress/high_quality` is enabled.
- `compress/lossy_quality: float = 0.7`: The quality to use when using the `Lossy` compression mode. Higher values result in better quality, at the cost of larger file sizes. Lossy quality does not affect memory usage of the imported texture, only its file size on disk.
- `compress/mode: int = 1`: The compression mode to use. Each compression mode provides a different tradeoff:
- `compress/rdo_quality_loss: float = 0.0` *(since 4.5)*: If greater than or equal to `0.01`, enables Rate-Distortion Optimization (RDO) to reduce file size. Higher values result in smaller file sizes but lower quality.
- `compress/uastc_level: int = 0` *(since 4.5)*: The UASTC encoding level. Higher values result in better quality but make encoding times longer.
- `mipmaps/generate: bool = true`: If `true`, smaller versions of the texture are generated on import. For example, a 64×64 texture will generate 6 mipmaps (32×32, 16×16, 8×8, 4×4, 2×2, 1×1). This has several benefits:
- `mipmaps/limit: int = -1`: Unimplemented. This currently has no effect when changed.
- `slices/arrangement: int = 1`: Controls how the cubemap's texture is internally laid out. When using high-resolution cubemaps, `2×3` and `3×2` are less prone to exceeding hardware texture size limits compared to `1×6` and `6×1`.

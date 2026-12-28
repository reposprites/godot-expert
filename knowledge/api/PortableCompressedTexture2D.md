# PortableCompressedTexture2D (Godot 4.8)

Inherits: `Texture2D`

Provides a compressed texture for disk and/or VRAM in a way that is portable.

## Properties

- `keep_compressed_buffer: bool = false`: If `true`, when running in the editor, this texture will keep the source-compressed data in memory, allowing the data to persist after loading. Otherwise, the source-compressed data is lost after loading and the texture can't be re-saved.
- `resource_local_to_scene: bool = false`
- `size_override: Vector2 = Vector2(0, 0)`: Allows overriding the texture's size (for 2D only).

## Methods

- `create_from_image(image: Image, compression_mode: int, normal_map: bool = false, lossy_quality: float = 0.8) -> void`: Initializes the compressed texture from a base image. The compression mode must be provided.
- `get_compression_mode() -> int const`: Return the compression mode used (valid after initialized).
- `is_keeping_all_compressed_buffers() -> bool static`: Returns `true` if the flag is overridden for all textures of this type.
- `set_basisu_compressor_params(uastc_level: int, rdo_quality_loss: float) -> void` *(since 4.5)*: Sets the compressor parameters for Basis Universal compression. See also the settings in `ResourceImporterTexture`.
- `set_keep_all_compressed_buffers(keep: bool) -> void static`: If `keep` is `true`, overrides the flag globally for all textures of this type. This is used primarily by the editor.

## Constants

- `COMPRESSION_MODE_LOSSLESS = 0 [CompressionMode]`
- `COMPRESSION_MODE_LOSSY = 1 [CompressionMode]`
- `COMPRESSION_MODE_BASIS_UNIVERSAL = 2 [CompressionMode]`
- `COMPRESSION_MODE_S3TC = 3 [CompressionMode]`
- `COMPRESSION_MODE_ETC2 = 4 [CompressionMode]`
- `COMPRESSION_MODE_BPTC = 5 [CompressionMode]`
- `COMPRESSION_MODE_ASTC = 6 [CompressionMode]` *(since 4.5)*

## Removed (do NOT use, old AI training data may still suggest these)

- `_data: PackedByteArray = PackedByteArray()` (last seen in 4.3)
- `get_format() -> int const` (last seen in 4.6)

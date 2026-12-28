# ResourceImporterStreamedTexture (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.8

Imports an image as a streaming-capable texture for dynamic mipmap loading.

## Properties

- `compress/channel_pack: int = 0`: Controls how color channels should be used in the imported texture.
- `compress/hdr_compression: int = 1`: Controls how VRAM compression should be performed for HDR images.
- `compress/high_quality: bool = false`: If `true`, uses BPTC compression on desktop platforms and ASTC compression on mobile platforms. When using BPTC, BC7 is used for SDR textures and BC6H is used for HDR textures.
- `compress/normal_map: int = 0`: When using a texture as normal map, only the red and green channels are required. Given regular texture compression algorithms produce artifacts that don't look that nice in normal maps, the RGTC compression format is the best fit for this data. Forcing this option to Enable will make Godot import the image as RGTC compressed. By default, it's set to Detect. This means that if the texture is ever detected to be used as a normal map, it will be changed to Enable and reimported automatically.
- `roughness/mode: int = 0`: The color channel to consider as a roughness map in this texture. Only effective if Roughness > Src Normal is not empty.
- `roughness/src_normal: String = ""`: The path to the texture to consider as a normal map for roughness filtering on import. Specifying this can help decrease specular aliasing slightly in 3D.
- `streaming/max_lod_override: int = 0`: The maximum LOD (mipmap level) that can be loaded for this texture. Lower values allow higher resolution. A value of `0` uses the global setting from `ProjectSettings.rendering/textures/streaming/max_lod`. Values `1` to `14` correspond to LOD levels `0` to `13`.
- `streaming/min_lod_override: int = 0`: The minimum LOD (mipmap level) the texture starts at when loaded. Higher values result in lower initial resolution. A value of `0` uses the global setting from `ProjectSettings.rendering/textures/streaming/min_lod`. Values `1` to `14` correspond to LOD levels `0` to `13`.

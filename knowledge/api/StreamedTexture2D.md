# StreamedTexture2D (Godot 4.8)

Inherits: `Texture2D`
New in 4.8

A texture that supports dynamic mipmap streaming for optimized VRAM usage.

## Properties

- `load_path: String = ""`: The `StreamedTexture2D`'s file path to a `.stex` file.
- `max_lod_override: int = 0`: Overrides the maximum LOD (mipmap level) that can be loaded for this specific texture. Lower values allow higher resolution. A value of `0` uses the global setting from `ProjectSettings.rendering/textures/streaming/max_lod`. Values `1` to `14` correspond to LOD levels `0` to `13`.
- `min_lod_override: int = 0`: Overrides the minimum LOD (mipmap level) this texture starts at when loaded. Higher values result in lower initial resolution. A value of `0` uses the global setting from `ProjectSettings.rendering/textures/streaming/min_lod`. Values `1` to `14` correspond to LOD levels `0` to `13`.
- `resource_local_to_scene: bool = false`

## Methods

- `load(path: String) -> int`: Loads the texture from the specified `path`.

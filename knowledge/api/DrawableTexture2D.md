# DrawableTexture2D (Godot 4.8)

Inherits: `Texture2D`
New in 4.7

A 2D texture that supports drawing to itself via Blit calls.

## Properties

- `resource_local_to_scene: bool = false`

## Methods

- `blit_rect(rect: Rect2i, source: Texture2D, modulate: Color = Color(1, 1, 1, 1), mipmap: int = 0, material: Material = null) -> void`: Draws to given `rect` on this texture by copying from the given `source`. A `modulate` color can be passed in for the shader to use, but defaults to White. The `mipmap` value can specify a draw to a lower mipmap level. The `material` parameter can take a ShaderMaterial with a TextureBlit Shader for custom drawing behavior.
- `blit_rect_multi(rect: Rect2i, sources: Texture2D[], extra_targets: DrawableTexture2D[], modulate: Color = Color(1, 1, 1, 1), mipmap: int = 0, material: Material = null) -> void`: Draws to the given `rect` on this texture, as well as on up to 3 DrawableTexture `extra_targets`. All `extra_targets` must be the same size and DrawableFormat as the original target, otherwise the Shader may fail. Expects up to 4 Texture `sources`, but will replace missing `sources` with default Black Textures.
- `generate_mipmaps() -> void`: Re-calculates the mipmaps for this texture on demand.
- `get_use_mipmaps() -> bool const`: Returns `true` if mipmaps are set to be used on this DrawableTexture.
- `set_format(format: int) -> void`: Sets the format of this DrawableTexture.
- `set_use_mipmaps(mipmaps: bool) -> void`: Sets if mipmaps should be used on this DrawableTexture.
- `setup(width: int, height: int, format: int, color: Color = Color(1, 1, 1, 1), use_mipmaps: bool = false) -> void`: Initializes the DrawableTexture to a White texture of the given `width`, `height`, and `format`.

## Constants

- `DRAWABLE_FORMAT_RGBA8 = 0 [DrawableFormat]`: OpenGL texture format RGBA with four components, each with a bitdepth of 8.
- `DRAWABLE_FORMAT_RGBA8_SRGB = 1 [DrawableFormat]`: OpenGL texture format RGBA with four components, each with a bitdepth of 8.
- `DRAWABLE_FORMAT_RGBAH = 2 [DrawableFormat]`: OpenGL texture format GL_RGBA16F where there are four components, each a 16-bit "half-precision" floating-point value.
- `DRAWABLE_FORMAT_RGBAF = 3 [DrawableFormat]`: OpenGL texture format GL_RGBA32F where there are four components, each a 32-bit floating-point value.

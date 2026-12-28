# RDTextureView (Godot 4.8)

Inherits: `RefCounted`

Texture view (used by `RenderingDevice`).

## Properties

- `format_override: int = 232`: Optional override for the data format to return sampled values in. The corresponding `RDTextureFormat` must have had this added as a shareable format. The default value of `RenderingDevice.DATA_FORMAT_MAX` does not override the format.
- `swizzle_a: int = 6`: The channel to sample when sampling the alpha channel.
- `swizzle_b: int = 5`: The channel to sample when sampling the blue color channel.
- `swizzle_g: int = 4`: The channel to sample when sampling the green color channel.
- `swizzle_r: int = 3`: The channel to sample when sampling the red color channel.

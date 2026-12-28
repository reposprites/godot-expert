# RDTextureFormat (Godot 4.8)

Inherits: `RefCounted`

Texture format (used by `RenderingDevice`).

## Properties

- `array_layers: int = 1`: The number of layers in the texture. Only relevant for 2D texture arrays.
- `depth: int = 1`: The texture's depth (in pixels). This is always `1` for 2D textures.
- `format: int = 8`: The texture's pixel data format.
- `height: int = 1`: The texture's height (in pixels).
- `is_discardable: bool = false` *(since 4.4)*: If a texture is discardable, its contents do not need to be preserved between frames. This flag is only relevant when the texture is used as target in a draw list.
- `is_resolve_buffer: bool = false` *(since 4.4)*: The texture will be used as the destination of a resolve operation.
- `mipmaps: int = 1`: The number of mipmaps available in the texture.
- `samples: int = 0`: The number of samples used when sampling the texture.
- `texture_type: int = 1`: The texture type.
- `usage_bits: int = 0`: The texture's usage bits, which determine what can be done using the texture.
- `width: int = 1`: The texture's width (in pixels).

## Methods

- `add_shareable_format(format: int) -> void`: Adds `format` as a valid format for the corresponding `RDTextureView`'s `RDTextureView.format_override` property. If any format is added as shareable, then the main `format` must also be added.
- `remove_shareable_format(format: int) -> void`: Removes `format` from the list of valid formats that the corresponding `RDTextureView`'s `RDTextureView.format_override` property can be set to.

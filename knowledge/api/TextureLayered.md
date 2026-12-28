# TextureLayered (Godot 4.8)

Inherits: `Texture`

Base class for texture types which contain the data of multiple `Image`s. Each image is of the same size and format.

## Methods

- `_get_format() -> int virtual required const`: Called when the `TextureLayered`'s format is queried.
- `_get_height() -> int virtual required const`: Called when the `TextureLayered`'s height is queried.
- `_get_layer_data(layer_index: int) -> Image virtual required const`: Called when the data for a layer in the `TextureLayered` is queried.
- `_get_layered_type() -> int virtual required const`: Called when the layers' type in the `TextureLayered` is queried.
- `_get_layers() -> int virtual required const`: Called when the number of layers in the `TextureLayered` is queried.
- `_get_width() -> int virtual required const`: Called when the `TextureLayered`'s width queried.
- `_has_mipmaps() -> bool virtual required const`: Called when the presence of mipmaps in the `TextureLayered` is queried.
- `get_format() -> int const`: Returns the current format being used by this texture.
- `get_height() -> int const`: Returns the height of the texture in pixels. Height is typically represented by the Y axis.
- `get_layer_data(layer: int) -> Image const`: Returns an `Image` resource with the data from specified `layer`.
- `get_layered_type() -> int const`: Returns the `TextureLayered`'s type. The type determines how the data is accessed, with cubemaps having special types.
- `get_layers() -> int const`: Returns the number of referenced `Image`s.
- `get_width() -> int const`: Returns the width of the texture in pixels. Width is typically represented by the X axis.
- `has_mipmaps() -> bool const`: Returns `true` if the layers have generated mipmaps.

## Constants

- `LAYERED_TYPE_2D_ARRAY = 0 [LayeredType]`: Texture is a generic `Texture2DArray`.
- `LAYERED_TYPE_CUBEMAP = 1 [LayeredType]`: Texture is a `Cubemap`, with each side in its own layer (6 in total).
- `LAYERED_TYPE_CUBEMAP_ARRAY = 2 [LayeredType]`: Texture is a `CubemapArray`, with each cubemap being made of 6 layers.

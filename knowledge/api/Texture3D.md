# Texture3D (Godot 4.8)

Inherits: `Texture`

Base class for 3-dimensional textures.

## Methods

- `_get_data() -> Image[] virtual required const`: Called when the `Texture3D`'s data is queried.
- `_get_depth() -> int virtual required const`: Called when the `Texture3D`'s depth is queried.
- `_get_format() -> int virtual required const`: Called when the `Texture3D`'s format is queried.
- `_get_height() -> int virtual required const`: Called when the `Texture3D`'s height is queried.
- `_get_width() -> int virtual required const`: Called when the `Texture3D`'s width is queried.
- `_has_mipmaps() -> bool virtual required const`: Called when the presence of mipmaps in the `Texture3D` is queried.
- `create_placeholder() -> Resource const`: Creates a placeholder version of this resource (`PlaceholderTexture3D`).
- `get_data() -> Image[] const`: Returns the `Texture3D`'s data as an array of `Image`s. Each `Image` represents a `slice` of the `Texture3D`, with different slices mapping to different depth (Z axis) levels.
- `get_depth() -> int const`: Returns the `Texture3D`'s depth in pixels. Depth is typically represented by the Z axis (a dimension not present in `Texture2D`).
- `get_format() -> int const`: Returns the current format being used by this texture.
- `get_height() -> int const`: Returns the `Texture3D`'s height in pixels. Width is typically represented by the Y axis.
- `get_width() -> int const`: Returns the `Texture3D`'s width in pixels. Width is typically represented by the X axis.
- `has_mipmaps() -> bool const`: Returns `true` if the `Texture3D` has generated mipmaps.

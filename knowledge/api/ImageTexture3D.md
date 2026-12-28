# ImageTexture3D (Godot 4.8)

Inherits: `Texture3D`

Texture with 3 dimensions.

## Methods

- `create(format: int, width: int, height: int, depth: int, use_mipmaps: bool, data: Image[]) -> int`: Creates the `ImageTexture3D` with specified `format`, `width`, `height`, and `depth`. If `use_mipmaps` is `true`, generates mipmaps for the `ImageTexture3D`.
- `update(data: Image[]) -> void`: Replaces the texture's existing data with the layers specified in `data`. The size of `data` must match the parameters that were used for `create`. In other words, the texture cannot be resized or have its format changed by calling `update`.

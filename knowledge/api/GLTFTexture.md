# GLTFTexture (Godot 4.8)

Inherits: `Resource`

GLTFTexture represents a texture in a glTF file.

## Properties

- `sampler: int = -1`: ID of the texture sampler to use when sampling the image. If -1, then the default texture sampler is used (linear filtering, and repeat wrapping in both axes).
- `src_image: int = -1`: The index of the image associated with this texture, see `GLTFState.get_images`. If -1, then this texture does not have an image assigned.

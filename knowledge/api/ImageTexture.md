# ImageTexture (Godot 4.8)

Inherits: `Texture2D`

A `Texture2D` based on an `Image`.

## Properties

- `resource_local_to_scene: bool = false`

## Methods

- `create_from_image(image: Image) -> ImageTexture static`: Creates a new `ImageTexture` and initializes it by allocating and setting the data from an `Image`.
- `set_image(image: Image) -> void`: Replaces the texture's data with a new `Image`. This will re-allocate new memory for the texture.
- `set_size_override(size: Vector2i) -> void`: Resizes the texture to the specified dimensions.
- `update(image: Image) -> void`: Replaces the texture's data with a new `Image`.

## Removed (do NOT use, old AI training data may still suggest these)

- `get_format() -> int const` (last seen in 4.6)

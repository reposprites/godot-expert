# ExternalTexture (Godot 4.8)

Inherits: `Texture2D`
New in 4.4

Texture which displays the content of an external buffer.

## Properties

- `resource_local_to_scene: bool = false`
- `size: Vector2 = Vector2(256, 256)`: External texture size.

## Methods

- `get_external_texture_id() -> int const`: Returns the external texture ID.
- `set_external_buffer_id(external_buffer_id: int) -> void`: Sets the external buffer ID.

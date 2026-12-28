# MeshTexture (Godot 4.8)

Inherits: `Texture2D`

Simple texture that uses a mesh to draw itself.

## Properties

- `base_texture: Texture2D`: Sets the base texture that the Mesh will use to draw.
- `image_size: Vector2 = Vector2(0, 0)`: Sets the size of the image, needed for reference.
- `mesh: Mesh`: Sets the mesh used to draw. It must be a mesh using 2D vertices.
- `resource_local_to_scene: bool = false`

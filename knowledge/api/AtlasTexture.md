# AtlasTexture (Godot 4.8)

Inherits: `Texture2D`

A texture that crops out part of another Texture2D.

## Properties

- `atlas: Texture2D`: The texture that contains the atlas. Can be any type inheriting from `Texture2D`, including another `AtlasTexture`.
- `filter_clip: bool = false`: If `true`, the area outside of the `region` is clipped to avoid bleeding of the surrounding texture pixels.
- `margin: Rect2 = Rect2(0, 0, 0, 0)`: The margin around the `region`. Useful for small adjustments. If the `Rect2.size` of this property ("w" and "h" in the editor) is set, the drawn texture is resized to fit within the margin.
- `region: Rect2 = Rect2(0, 0, 0, 0)`: The region used to draw the `atlas`. If either dimension of the region's size is `0`, the value from `atlas` size will be used for that axis instead.
- `resource_local_to_scene: bool = false`

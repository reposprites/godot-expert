# ViewportTexture (Godot 4.8)

Inherits: `Texture2D`

Provides the content of a `Viewport` as a dynamic texture.

## Properties

- `viewport_path: NodePath = NodePath("")`: The path to the `Viewport` node to display. This is relative to the local scene root (see `Resource.get_local_scene`), `not` to the nodes that use this texture.

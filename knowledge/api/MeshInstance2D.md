# MeshInstance2D (Godot 4.8)

Inherits: `Node2D`

Node used for displaying a `Mesh` in 2D.

## Properties

- `mesh: Mesh`: The `Mesh` that will be drawn by the `MeshInstance2D`.
- `texture: Texture2D`: The `Texture2D` that will be used if using the default `CanvasItemMaterial`. Can be accessed as `TEXTURE` in CanvasItem shader.

## Signals

- `texture_changed()`: Emitted when the `texture` is changed.

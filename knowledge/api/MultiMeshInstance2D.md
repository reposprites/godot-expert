# MultiMeshInstance2D (Godot 4.8)

Inherits: `Node2D`

Node that instances a `MultiMesh` in 2D.

## Properties

- `multimesh: MultiMesh`: The `MultiMesh` that will be drawn by the `MultiMeshInstance2D`.
- `texture: Texture2D`: The `Texture2D` that will be used if using the default `CanvasItemMaterial`. Can be accessed as `TEXTURE` in CanvasItem shader.

## Signals

- `texture_changed()`: Emitted when the `texture` is changed.

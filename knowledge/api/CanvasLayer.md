# CanvasLayer (Godot 4.8)

Inherits: `Node`

A node used for independent rendering of objects within a 2D scene.

## Properties

- `custom_viewport: Node`: The custom `Viewport` node assigned to the `CanvasLayer`. If `null`, uses the default viewport instead.
- `follow_viewport_enabled: bool = false`: If enabled, the `CanvasLayer` maintains its position in world space. If disabled, the `CanvasLayer` stays in a fixed position on the screen.
- `follow_viewport_scale: float = 1.0`: Scales the layer when using `follow_viewport_enabled`. Layers moving into the foreground should have increasing scales, while layers moving into the background should have decreasing scales.
- `layer: int = 1`: Layer index for draw order. Lower values are drawn behind higher values.
- `offset: Vector2 = Vector2(0, 0)`: The layer's base offset.
- `rotation: float = 0.0`: The layer's rotation in radians.
- `scale: Vector2 = Vector2(1, 1)`: The layer's scale.
- `transform: Transform2D = Transform2D(1, 0, 0, 1, 0, 0)`: The layer's transform.
- `visible: bool = true`: If `false`, any `CanvasItem` under this `CanvasLayer` will be hidden.

## Methods

- `get_canvas() -> RID const`: Returns the RID of the canvas used by this layer.
- `get_final_transform() -> Transform2D const`: Returns the transform from the `CanvasLayer`'s coordinate system to the `Viewport`'s coordinate system.
- `hide() -> void`: Hides any `CanvasItem` under this `CanvasLayer`. This is equivalent to setting `visible` to `false`.
- `show() -> void`: Shows any `CanvasItem` under this `CanvasLayer`. This is equivalent to setting `visible` to `true`.

## Signals

- `visibility_changed()`: Emitted when visibility of the layer is changed. See `visible`.

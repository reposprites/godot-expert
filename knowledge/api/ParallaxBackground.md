# ParallaxBackground (Godot 4.8)

Inherits: `CanvasLayer`
**Deprecated**: Use the `Parallax2D` node instead.

A node used to create a parallax scrolling background.

## Properties

- `layer: int = -100`
- `scroll_base_offset: Vector2 = Vector2(0, 0)`: The base position offset for all `ParallaxLayer` children.
- `scroll_base_scale: Vector2 = Vector2(1, 1)`: The base motion scale for all `ParallaxLayer` children.
- `scroll_ignore_camera_zoom: bool = false`: If `true`, elements in `ParallaxLayer` child aren't affected by the zoom level of the camera.
- `scroll_limit_begin: Vector2 = Vector2(0, 0)`: Top-left limits for scrolling to begin. If the camera is outside of this limit, the background will stop scrolling. Must be lower than `scroll_limit_end` to work.
- `scroll_limit_end: Vector2 = Vector2(0, 0)`: Bottom-right limits for scrolling to end. If the camera is outside of this limit, the background will stop scrolling. Must be higher than `scroll_limit_begin` to work.
- `scroll_offset: Vector2 = Vector2(0, 0)`: The ParallaxBackground's scroll value. Calculated automatically when using a `Camera2D`, but can be used to manually manage scrolling when no camera is present.

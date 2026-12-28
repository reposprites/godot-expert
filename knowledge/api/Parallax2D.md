# Parallax2D (Godot 4.8)

Inherits: `Node2D`
New in 4.3

A node used to create a parallax scrolling background.

## Properties

- `autoscroll: Vector2 = Vector2(0, 0)`: Velocity at which the offset scrolls automatically, in pixels per second.
- `follow_viewport: bool = true`: If `true`, this `Parallax2D` is offset by the current camera's position. If the `Parallax2D` is in a `CanvasLayer` separate from the current camera, it may be desired to match the value with `CanvasLayer.follow_viewport_enabled`.
- `ignore_camera_scroll: bool = false`: If `true`, `Parallax2D`'s position is not affected by the position of the camera.
- `limit_begin: Vector2 = Vector2(-10000000, -10000000)`: Top-left limits for scrolling to begin. If the camera is outside of this limit, the `Parallax2D` stops scrolling. Must be lower than `limit_end` minus the viewport size to work.
- `limit_end: Vector2 = Vector2(10000000, 10000000)`: Bottom-right limits for scrolling to end. If the camera is outside of this limit, the `Parallax2D` will stop scrolling. Must be higher than `limit_begin` and the viewport size combined to work.
- `physics_interpolation_mode: int = 2`
- `repeat_size: Vector2 = Vector2(0, 0)`: Repeats the `Texture2D` of each of this node's children and offsets them by this value. When scrolling, the node's position loops, giving the illusion of an infinite scrolling background if the values are larger than the screen size. If an axis is set to `0`, the `Texture2D` will not be repeated.
- `repeat_times: int = 1`: Overrides the amount of times the texture repeats. Each texture copy spreads evenly from the original by `repeat_size`. Useful for when zooming out with a camera.
- `screen_offset: Vector2 = Vector2(0, 0)`: Offset used to scroll this `Parallax2D`. This value is updated automatically unless `ignore_camera_scroll` is `true`.
- `scroll_offset: Vector2 = Vector2(0, 0)`: The `Parallax2D`'s offset. Similar to `screen_offset` and `Node2D.position`, but will not be overridden.
- `scroll_scale: Vector2 = Vector2(1, 1)`: Multiplier to the final `Parallax2D`'s offset. Can be used to simulate distance from the camera.

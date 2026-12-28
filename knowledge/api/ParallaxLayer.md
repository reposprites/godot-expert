# ParallaxLayer (Godot 4.8)

Inherits: `Node2D`
**Deprecated**: Use the `Parallax2D` node instead.

A parallax scrolling layer to be used with `ParallaxBackground`.

## Properties

- `motion_mirroring: Vector2 = Vector2(0, 0)`: The interval, in pixels, at which the `ParallaxLayer` is drawn repeatedly. Useful for creating an infinitely scrolling background. If an axis is set to `0`, the `ParallaxLayer` will be drawn only once along that direction.
- `motion_offset: Vector2 = Vector2(0, 0)`: The ParallaxLayer's offset relative to the parent ParallaxBackground's `ParallaxBackground.scroll_offset`.
- `motion_scale: Vector2 = Vector2(1, 1)`: Multiplies the ParallaxLayer's motion. If an axis is set to `0`, it will not scroll.
- `physics_interpolation_mode: int = 2` *(since 4.3)*

# SubViewport (Godot 4.8)

Inherits: `Viewport`

An interface to a game world that doesn't create a window or draw to the screen directly.

## Properties

- `render_target_clear_mode: int = 0`: The clear mode when the sub-viewport is used as a render target.
- `render_target_update_mode: int = 2`: The update mode when the sub-viewport is used as a render target.
- `size: Vector2i = Vector2i(512, 512)`: The width and height of the sub-viewport. Must be set to a value greater than or equal to 2 pixels on both dimensions. Otherwise, nothing will be displayed.
- `size_2d_override: Vector2i = Vector2i(0, 0)`: The 2D size override of the sub-viewport. If either the width or height is `0`, the override is disabled.
- `size_2d_override_stretch: bool = false`: If `true`, the 2D size override affects stretch as well.
- `view_count: int = 1` *(since 4.7)*: The number of view layers we are rendering to. Set this to `2` to enable stereo rendering.

## Constants

- `CLEAR_MODE_ALWAYS = 0 [ClearMode]`: Always clear the render target before drawing.
- `CLEAR_MODE_NEVER = 1 [ClearMode]`: Never clear the render target.
- `CLEAR_MODE_ONCE = 2 [ClearMode]`: Clear the render target on the next frame, then switch to `CLEAR_MODE_NEVER`.
- `UPDATE_DISABLED = 0 [UpdateMode]`: Do not update the render target.
- `UPDATE_ONCE = 1 [UpdateMode]`: Update the render target once, then switch to `UPDATE_DISABLED`.
- `UPDATE_WHEN_VISIBLE = 2 [UpdateMode]`: Update the render target only when it is visible. This is the default value.
- `UPDATE_WHEN_PARENT_VISIBLE = 3 [UpdateMode]`: Update the render target only when its parent is visible.
- `UPDATE_ALWAYS = 4 [UpdateMode]`: Always update the render target.

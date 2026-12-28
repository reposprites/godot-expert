# BackBufferCopy (Godot 4.8)

Inherits: `Node2D`

A node that copies a region of the screen to a buffer for access in shader code.

## Properties

- `copy_mode: int = 1`: Buffer mode.
- `rect: Rect2 = Rect2(-100, -100, 200, 200)`: The area covered by the `BackBufferCopy`. Only used if `copy_mode` is `COPY_MODE_RECT`.

## Constants

- `COPY_MODE_DISABLED = 0 [CopyMode]`: Disables the buffering mode. This means the `BackBufferCopy` node will directly use the portion of screen it covers.
- `COPY_MODE_RECT = 1 [CopyMode]`: `BackBufferCopy` buffers a rectangular region.
- `COPY_MODE_VIEWPORT = 2 [CopyMode]`: `BackBufferCopy` buffers the entire screen.

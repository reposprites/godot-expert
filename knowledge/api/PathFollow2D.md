# PathFollow2D (Godot 4.8)

Inherits: `Node2D`

Point sampler for a `Path2D`.

## Properties

- `cubic_interp: bool = true`: If `true`, the position between two cached points is interpolated cubically, and linearly otherwise.
- `h_offset: float = 0.0`: The node's offset along the curve.
- `loop: bool = true`: If `true`, any offset outside the path's length will wrap around, instead of stopping at the ends. Use it for cyclic paths.
- `progress: float = 0.0`: The distance along the path, in pixels. Changing this value sets this node's position to a point within the path.
- `progress_ratio: float = 0.0`: The distance along the path as a number in the range 0.0 (for the first vertex) to 1.0 (for the last). This is just another way of expressing the progress within the path, as the offset supplied is multiplied internally by the path's length.
- `rotates: bool = true`: If `true`, this node rotates to follow the path, with the +X direction facing forward on the path.
- `v_offset: float = 0.0`: The node's offset perpendicular to the curve.

## Removed (do NOT use, old AI training data may still suggest these)

- `lookahead: float = 4.0` (last seen in 4.0)

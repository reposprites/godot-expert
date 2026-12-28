# RootMotionView (Godot 4.8)

Inherits: `VisualInstance3D`

Editor-only helper for setting up root motion in `AnimationMixer`.

## Properties

- `animation_path: NodePath = NodePath("")`: Path to an `AnimationMixer` node to use as a basis for root motion.
- `cell_size: float = 1.0`: The grid's cell size in 3D units.
- `color: Color = Color(0.5, 0.5, 1, 1)`: The grid's color.
- `radius: float = 10.0`: The grid's radius in 3D units. The grid's opacity will fade gradually as the distance from the origin increases until this `radius` is reached.
- `zero_y: bool = true`: If `true`, the grid's points will all be on the same Y coordinate (`local` Y = 0). If `false`, the points' original Y coordinate is preserved.

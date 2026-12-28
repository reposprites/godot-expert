# SkeletonModification2D (Godot 4.8)

Inherits: `Resource`

Base class for resources that operate on `Bone2D`s in a `Skeleton2D`.

## Properties

- `enabled: bool = true`: If `true`, the modification's `_execute` function will be called by the `SkeletonModificationStack2D`.
- `execution_mode: int = 0`: The execution mode for the modification. This tells the modification stack when to execute the modification. Some modifications have settings that are only available in certain execution modes.

## Methods

- `_draw_editor_gizmo() -> void virtual`: Used for drawing `editor-only` modification gizmos. This function will only be called in the Godot editor and can be overridden to draw custom gizmos.
- `_execute(delta: float) -> void virtual`: Executes the given modification. This is where the modification performs whatever function it is designed to do.
- `_setup_modification(modification_stack: SkeletonModificationStack2D) -> void virtual`: Called when the modification is setup. This is where the modification performs initialization.
- `clamp_angle(angle: float, min: float, max: float, invert: bool) -> float`: Takes an angle and clamps it so it is within the passed-in `min` and `max` range. `invert` will inversely clamp the angle, clamping it to the range outside of the given bounds.
- `get_editor_draw_gizmo() -> bool const`: Returns whether this modification will call `_draw_editor_gizmo` in the Godot editor to draw modification-specific gizmos.
- `get_is_setup() -> bool const`: Returns whether this modification has been successfully setup or not.
- `get_modification_stack() -> SkeletonModificationStack2D`: Returns the `SkeletonModificationStack2D` that this modification is bound to. Through the modification stack, you can access the Skeleton2D the modification is operating on.
- `set_editor_draw_gizmo(draw_gizmo: bool) -> void`: Sets whether this modification will call `_draw_editor_gizmo` in the Godot editor to draw modification-specific gizmos.
- `set_is_setup(is_setup: bool) -> void`: Manually allows you to set the setup state of the modification. This function should only rarely be used, as the `SkeletonModificationStack2D` the modification is bound to should handle setting the modification up.

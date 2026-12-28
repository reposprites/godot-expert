# SkeletonModification2DStackHolder (Godot 4.8)

Inherits: `SkeletonModification2D`

A modification that holds and executes a `SkeletonModificationStack2D`.

## Methods

- `get_held_modification_stack() -> SkeletonModificationStack2D const`: Returns the `SkeletonModificationStack2D` that this modification is holding.
- `set_held_modification_stack(held_modification_stack: SkeletonModificationStack2D) -> void`: Sets the `SkeletonModificationStack2D` that this modification is holding. This modification stack will then be executed when this modification is executed.

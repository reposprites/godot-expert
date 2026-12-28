# Shape3D (Godot 4.8)

Inherits: `Resource`

Abstract base class for 3D shapes used for physics collision.

## Properties

- `custom_solver_bias: float = 0.0`: The shape's custom solver bias. Defines how much bodies react to enforce contact separation when this shape is involved.
- `margin: float = 0.04`: The collision margin for the shape. This is not used in Godot Physics.

## Methods

- `get_debug_mesh() -> ArrayMesh`: Returns the `ArrayMesh` used to draw the debug collision for this `Shape3D`.

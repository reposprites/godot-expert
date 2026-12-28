# GrooveJoint2D (Godot 4.8)

Inherits: `Joint2D`

A physics joint that restricts the movement of two 2D physics bodies to a fixed axis.

## Properties

- `initial_offset: float = 25.0`: The body B's initial anchor position defined by the joint's origin and a local offset `initial_offset` along the joint's Y axis (along the groove).
- `length: float = 50.0`: The groove's length. The groove is from the joint's origin towards `length` along the joint's local Y axis.

# Joint2D (Godot 4.8)

Inherits: `Node2D`

Abstract base class for all 2D physics joints.

## Properties

- `bias: float = 0.0`: When `node_a` and `node_b` move in different directions the `bias` controls how fast the joint pulls them back to their original position. The lower the `bias` the more the two bodies can pull on the joint.
- `disable_collision: bool = true`: If `true`, the two bodies bound together do not collide with each other.
- `node_a: NodePath = NodePath("")`: Path to the first body (A) attached to the joint. The node must inherit `PhysicsBody2D`.
- `node_b: NodePath = NodePath("")`: Path to the second body (B) attached to the joint. The node must inherit `PhysicsBody2D`.

## Methods

- `get_rid() -> RID const` *(since 4.2)*: Returns the joint's internal `RID` from the `PhysicsServer2D`.

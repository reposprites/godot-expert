# Joint3D (Godot 4.8)

Inherits: `Node3D`

Abstract base class for all 3D physics joints.

## Properties

- `exclude_nodes_from_collision: bool = true`: If `true`, the two bodies bound together do not collide with each other.
- `node_a: NodePath = NodePath("")`: Path to the first node (A) attached to the joint. The node must inherit `PhysicsBody3D`.
- `node_b: NodePath = NodePath("")`: Path to the second node (B) attached to the joint. The node must inherit `PhysicsBody3D`.
- `solver_priority: int = 1`: The priority specifies how accurately a joint is solved. Generally, higher values improve accuracy. This has very different implementations between Godot Physics and Jolt Physics:

## Methods

- `get_rid() -> RID const` *(since 4.2)*: Returns the joint's internal `RID` from the `PhysicsServer3D`.

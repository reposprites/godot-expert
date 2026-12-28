# PhysicalBone2D (Godot 4.8)

Inherits: `RigidBody2D`

A `RigidBody2D`-derived node used to make `Bone2D`s in a `Skeleton2D` react to physics.

## Properties

- `auto_configure_joint: bool = true`: If `true`, the `PhysicalBone2D` will automatically configure the first `Joint2D` child node. The automatic configuration is limited to setting up the node properties and positioning the `Joint2D`.
- `bone2d_index: int = -1`: The index of the `Bone2D` that this `PhysicalBone2D` should simulate.
- `bone2d_nodepath: NodePath = NodePath("")`: The `NodePath` to the `Bone2D` that this `PhysicalBone2D` should simulate.
- `follow_bone_when_simulating: bool = false`: If `true`, the `PhysicalBone2D` will keep the transform of the bone it is bound to when simulating physics.
- `simulate_physics: bool = false`: If `true`, the `PhysicalBone2D` will start simulating using physics. If `false`, the `PhysicalBone2D` will follow the transform of the `Bone2D` node.

## Methods

- `get_joint() -> Joint2D const`: Returns the first `Joint2D` child node, if one exists. This is mainly a helper function to make it easier to get the `Joint2D` that the `PhysicalBone2D` is autoconfiguring.
- `is_simulating_physics() -> bool const`: Returns a boolean that indicates whether the `PhysicalBone2D` is running and simulating using the Godot 2D physics engine. When `true`, the PhysicalBone2D node is using physics.

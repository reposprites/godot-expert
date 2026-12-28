# SkeletonModification2DJiggle (Godot 4.8)

Inherits: `SkeletonModification2D`

A modification that jiggles `Bone2D` nodes as they move towards a target.

## Properties

- `damping: float = 0.75`: The default amount of damping applied to the Jiggle joints, if they are not overridden. Higher values lead to more of the calculated velocity being applied.
- `gravity: Vector2 = Vector2(0, 6)`: The default amount of gravity applied to the Jiggle joints, if they are not overridden.
- `jiggle_data_chain_length: int = 0`: The amount of Jiggle joints in the Jiggle modification.
- `mass: float = 0.75`: The default amount of mass assigned to the Jiggle joints, if they are not overridden. Higher values lead to faster movements and more overshooting.
- `stiffness: float = 3.0`: The default amount of stiffness assigned to the Jiggle joints, if they are not overridden. Higher values act more like springs, quickly moving into the correct position.
- `target_nodepath: NodePath = NodePath("")`: The NodePath to the node that is the target for the Jiggle modification. This node is what the Jiggle chain will attempt to rotate the bone chain to.
- `use_gravity: bool = false`: Whether the gravity vector, `gravity`, should be applied to the Jiggle joints, assuming they are not overriding the default settings.

## Methods

- `get_collision_mask() -> int const`: Returns the collision mask used by the Jiggle modifier when collisions are enabled.
- `get_jiggle_joint_bone2d_node(joint_idx: int) -> NodePath const`: Returns the `Bone2D` node assigned to the Jiggle joint at `joint_idx`.
- `get_jiggle_joint_bone_index(joint_idx: int) -> int const`: Returns the index of the `Bone2D` node assigned to the Jiggle joint at `joint_idx`.
- `get_jiggle_joint_damping(joint_idx: int) -> float const`: Returns the amount of damping of the Jiggle joint at `joint_idx`.
- `get_jiggle_joint_gravity(joint_idx: int) -> Vector2 const`: Returns a `Vector2` representing the amount of gravity the Jiggle joint at `joint_idx` is influenced by.
- `get_jiggle_joint_mass(joint_idx: int) -> float const`: Returns the amount of mass of the jiggle joint at `joint_idx`.
- `get_jiggle_joint_override(joint_idx: int) -> bool const`: Returns a boolean that indicates whether the joint at `joint_idx` is overriding the default Jiggle joint data defined in the modification.
- `get_jiggle_joint_stiffness(joint_idx: int) -> float const`: Returns the stiffness of the Jiggle joint at `joint_idx`.
- `get_jiggle_joint_use_gravity(joint_idx: int) -> bool const`: Returns a boolean that indicates whether the joint at `joint_idx` is using gravity or not.
- `get_use_colliders() -> bool const`: Returns whether the jiggle modifier is taking physics colliders into account when solving.
- `reset() -> void` *(since 4.7)*: Resets the internal jiggle simulation state to the current bone positions, clearing velocity, acceleration, and accumulated forces.
- `set_collision_mask(collision_mask: int) -> void`: Sets the collision mask that the Jiggle modifier will use when reacting to colliders, if the Jiggle modifier is set to take colliders into account.
- `set_jiggle_joint_bone2d_node(joint_idx: int, bone2d_node: NodePath) -> void`: Sets the `Bone2D` node assigned to the Jiggle joint at `joint_idx`.
- `set_jiggle_joint_bone_index(joint_idx: int, bone_idx: int) -> void`: Sets the bone index, `bone_idx`, of the Jiggle joint at `joint_idx`. When possible, this will also update the `bone2d_node` of the Jiggle joint based on data provided by the linked skeleton.
- `set_jiggle_joint_damping(joint_idx: int, damping: float) -> void`: Sets the amount of damping of the Jiggle joint at `joint_idx`.
- `set_jiggle_joint_gravity(joint_idx: int, gravity: Vector2) -> void`: Sets the gravity vector of the Jiggle joint at `joint_idx`.
- `set_jiggle_joint_mass(joint_idx: int, mass: float) -> void`: Sets the of mass of the Jiggle joint at `joint_idx`.
- `set_jiggle_joint_override(joint_idx: int, override: bool) -> void`: Sets whether the Jiggle joint at `joint_idx` should override the default Jiggle joint settings. Setting this to `true` will make the joint use its own settings rather than the default ones attached to the modification.
- `set_jiggle_joint_stiffness(joint_idx: int, stiffness: float) -> void`: Sets the of stiffness of the Jiggle joint at `joint_idx`.
- `set_jiggle_joint_use_gravity(joint_idx: int, use_gravity: bool) -> void`: Sets whether the Jiggle joint at `joint_idx` should use gravity.
- `set_use_colliders(use_colliders: bool) -> void`: If `true`, the Jiggle modifier will take colliders into account, keeping them from entering into these collision objects.

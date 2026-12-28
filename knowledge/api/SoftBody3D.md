# SoftBody3D (Godot 4.8)

Inherits: `MeshInstance3D`

A deformable 3D physics mesh.

## Properties

- `collision_layer: int = 1`: The physics layers this SoftBody3D `is in`. Collision objects can exist in one or more of 32 different layers. See also `collision_mask`.
- `collision_mask: int = 1`: The physics layers this SoftBody3D `scans`. Collision objects can scan one or more of 32 different layers. See also `collision_layer`.
- `damping_coefficient: float = 0.01`: The body's damping coefficient. Higher values will slow down the body more noticeably when forces are applied.
- `disable_mode: int = 0`: Defines the behavior in physics when `Node.process_mode` is set to `Node.PROCESS_MODE_DISABLED`.
- `drag_coefficient: float = 0.0`: The body's drag coefficient. Higher values increase this body's air resistance.
- `linear_stiffness: float = 0.5`: Higher values will result in a stiffer body, while lower values will increase the body's ability to bend. The value can be between `0.0` and `1.0` (inclusive).
- `parent_collision_ignore: NodePath = NodePath("")`: `NodePath` to a `CollisionObject3D` this SoftBody3D should avoid clipping.
- `point_count: int` *(since 4.8)*: The number of vertices (points) on the soft body mesh.
- `pressure_coefficient: float = 0.0`: The pressure coefficient of this soft body. Simulate pressure build-up from inside this body. Higher values increase the strength of this effect.
- `ray_pickable: bool = true`: If `true`, the `SoftBody3D` will respond to `RayCast3D`s.
- `shrinking_factor: float = 0.0` *(since 4.5)*: Scales the rest lengths of `SoftBody3D`'s edge constraints. Positive values shrink the mesh, while negative values expand it. For example, a value of `0.1` shortens the edges of the mesh by 10%, while `-0.1` expands the edges by 10%.
- `simulation_precision: int = 5`: Increasing this value will improve the resulting simulation, but can affect performance. Use with care.
- `total_mass: float = 1.0`: The SoftBody3D's mass.

## Methods

- `add_collision_exception_with(body: Node) -> void`: Adds a body to the list of bodies that this body can't collide with.
- `apply_central_force(force: Vector3) -> void` *(since 4.5)*: Distributes and applies a force to all points. A force is time dependent and meant to be applied every physics update.
- `apply_central_impulse(impulse: Vector3) -> void` *(since 4.5)*: Distributes and applies an impulse to all points.
- `apply_force(point_index: int, force: Vector3) -> void` *(since 4.5)*: Applies a force to a point. A force is time dependent and meant to be applied every physics update.
- `apply_impulse(point_index: int, impulse: Vector3) -> void` *(since 4.5)*: Applies an impulse to a point.
- `get_collision_exceptions() -> PhysicsBody3D[]`: Returns an array of nodes that were added as collision exceptions for this body.
- `get_collision_layer_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `collision_layer` is enabled, given a `layer_number` between 1 and 32.
- `get_collision_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.
- `get_physics_rid() -> RID const`: Returns the internal `RID` used by the `PhysicsServer3D` for this body.
- `get_point_transform(point_index: int) -> Vector3`: Returns local translation of a vertex in the surface array.
- `is_point_pinned(point_index: int) -> bool const`: Returns `true` if vertex is set to pinned.
- `remove_collision_exception_with(body: Node) -> void`: Removes a body from the list of bodies that this body can't collide with.
- `set_collision_layer_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `collision_layer`, given a `layer_number` between 1 and 32.
- `set_collision_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.
- `set_point_pinned(point_index: int, pinned: bool, attachment_path: NodePath = NodePath(""), insert_at: int = -1) -> void`: Sets the pinned state of a surface vertex. When set to `true`, the optional `attachment_path` can define a `Node3D` the pinned vertex will be attached to.

## Constants

- `DISABLE_MODE_REMOVE = 0 [DisableMode]`: When `Node.process_mode` is set to `Node.PROCESS_MODE_DISABLED`, remove from the physics simulation to stop all physics interactions with this `SoftBody3D`.
- `DISABLE_MODE_KEEP_ACTIVE = 1 [DisableMode]`: When `Node.process_mode` is set to `Node.PROCESS_MODE_DISABLED`, do not affect the physics simulation.

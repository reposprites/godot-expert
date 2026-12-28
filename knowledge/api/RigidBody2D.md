# RigidBody2D (Godot 4.8)

Inherits: `PhysicsBody2D`

A 2D physics body that is moved by a physics simulation.

## Properties

- `angular_damp: float = 0.0`: Damps the body's rotation. By default, the body will use the `ProjectSettings.physics/2d/default_angular_damp` setting or any value override set by an `Area2D` the body is in. Depending on `angular_damp_mode`, you can set `angular_damp` to be added to or to replace the body's damping value.
- `angular_damp_mode: int = 0`: Defines how `angular_damp` is applied.
- `angular_velocity: float = 0.0`: The body's rotational velocity in `radians` per second.
- `can_sleep: bool = true`: If `true`, the body can enter sleep mode when there is no movement. See `sleeping`.
- `center_of_mass: Vector2 = Vector2(0, 0)`: The body's custom center of mass, relative to the body's origin position, when `center_of_mass_mode` is set to `CENTER_OF_MASS_MODE_CUSTOM`. This is the balanced point of the body, where applied forces only cause linear acceleration. Applying forces outside of the center of mass causes angular acceleration.
- `center_of_mass_mode: int = 0`: Defines the way the body's center of mass is set.
- `constant_force: Vector2 = Vector2(0, 0)`: The body's total constant positional forces applied during each physics update.
- `constant_torque: float = 0.0`: The body's total constant rotational forces applied during each physics update.
- `contact_monitor: bool = false`: If `true`, the RigidBody2D will emit signals when it collides with another body.
- `continuous_cd: int = 0`: Continuous collision detection mode.
- `custom_integrator: bool = false`: If `true`, the standard force integration (like gravity or damping) will be disabled for this body. Other than collision response, the body will only move as determined by the `_integrate_forces` method, if that virtual method is overridden.
- `freeze: bool = false`: If `true`, the body is frozen. Gravity and forces are not applied anymore.
- `freeze_mode: int = 0`: The body's freeze mode. Determines the body's behavior when `freeze` is `true`.
- `gravity_scale: float = 1.0`: Multiplies the gravity applied to the body. The body's gravity is calculated from the `ProjectSettings.physics/2d/default_gravity` project setting and/or any additional gravity vector applied by `Area2D`s.
- `inertia: float = 0.0`: The body's moment of inertia. This is like mass, but for rotation: it determines how much torque it takes to rotate the body. The moment of inertia is usually computed automatically from the mass and the shapes, but this property allows you to set a custom value.
- `linear_damp: float = 0.0`: Damps the body's movement. By default, the body will use the `ProjectSettings.physics/2d/default_linear_damp` setting or any value override set by an `Area2D` the body is in. Depending on `linear_damp_mode`, you can set `linear_damp` to be added to or to replace the body's damping value.
- `linear_damp_mode: int = 0`: Defines how `linear_damp` is applied.
- `linear_velocity: Vector2 = Vector2(0, 0)`: The body's linear velocity in pixels per second. Can be used sporadically, but `don't set this every frame`, because physics may run in another thread and runs at a different granularity. Use `_integrate_forces` as your process loop for precise control of the body state.
- `lock_rotation: bool = false`: If `true`, the body cannot rotate. Gravity and forces only apply linear movement.
- `mass: float = 1.0`: The body's mass.
- `max_contacts_reported: int = 0`: The maximum number of contacts that will be recorded. Requires a value greater than 0 and `contact_monitor` to be set to `true` to start to register contacts. Use `get_contact_count` to retrieve the count or `get_colliding_bodies` to retrieve bodies that have been collided with.
- `physics_material_override: PhysicsMaterial`: The physics material override for the body.
- `sleeping: bool = false`: If `true`, the body will not move and will not calculate forces until woken up by another body through, for example, a collision, or by using the `apply_impulse` or `apply_force` methods.

## Methods

- `_integrate_forces(state: PhysicsDirectBodyState2D) -> void virtual`: Called during physics processing, allowing you to read and safely modify the simulation state for the object. By default, it is called before the standard force integration, but the `custom_integrator` property allows you to disable the standard force integration and do fully custom force integration for a body.
- `add_constant_central_force(force: Vector2) -> void`: Adds a constant directional force without affecting rotation that keeps being applied over time until cleared with `constant_force = Vector2(0, 0)`.
- `add_constant_force(force: Vector2, position: Vector2 = Vector2(0, 0)) -> void`: Adds a constant positioned force to the body that keeps being applied over time until cleared with `constant_force = Vector2(0, 0)`.
- `add_constant_torque(torque: float) -> void`: Adds a constant rotational force without affecting position that keeps being applied over time until cleared with `constant_torque = 0`.
- `apply_central_force(force: Vector2) -> void`: Applies a directional force without affecting rotation. A force is time dependent and meant to be applied every physics update.
- `apply_central_impulse(impulse: Vector2 = Vector2(0, 0)) -> void`: Applies a directional impulse without affecting rotation.
- `apply_force(force: Vector2, position: Vector2 = Vector2(0, 0)) -> void`: Applies a positioned force to the body. A force is time dependent and meant to be applied every physics update.
- `apply_impulse(impulse: Vector2, position: Vector2 = Vector2(0, 0)) -> void`: Applies a positioned impulse to the body.
- `apply_torque(torque: float) -> void`: Applies a rotational force without affecting position. A force is time dependent and meant to be applied every physics update.
- `apply_torque_impulse(torque: float) -> void`: Applies a rotational impulse to the body without affecting the position.
- `get_colliding_bodies() -> Node2D[] const`: Returns a list of the bodies colliding with this one. Requires `contact_monitor` to be set to `true` and `max_contacts_reported` to be set high enough to detect all the collisions.
- `get_contact_count() -> int const`: Returns the number of contacts this body has with other bodies. By default, this returns 0 unless bodies are configured to monitor contacts (see `contact_monitor`).
- `get_velocity_at_local_position(local_position: Vector2) -> Vector2 const` *(since 4.8)*: Returns the body's velocity at the given relative position.
- `get_velocity_at_position(global_point: Vector2) -> Vector2 const` *(since 4.8)*: Returns the body's velocity at the given global position.
- `set_axis_velocity(axis_velocity: Vector2) -> void`: Sets the body's velocity on the given axis. The velocity in the given vector axis will be set as the given vector length. This is useful for jumping behavior.

## Signals

- `body_entered(body: Node)`: Emitted when a collision with another `PhysicsBody2D` or `TileMap` occurs. Requires `contact_monitor` to be set to `true` and `max_contacts_reported` to be set high enough to detect all the collisions. `TileMap`s are detected if the `TileSet` has Collision `Shape2D`s.
- `body_exited(body: Node)`: Emitted when the collision with another `PhysicsBody2D` or `TileMap` ends. Requires `contact_monitor` to be set to `true` and `max_contacts_reported` to be set high enough to detect all the collisions. `TileMap`s are detected if the `TileSet` has Collision `Shape2D`s.
- `body_shape_entered(body_rid: RID, body: Node, body_shape_index: int, local_shape_index: int)`: Emitted when one of this RigidBody2D's `Shape2D`s collides with another `PhysicsBody2D` or `TileMap`'s `Shape2D`s. Requires `contact_monitor` to be set to `true` and `max_contacts_reported` to be set high enough to detect all the collisions. `TileMap`s are detected if the `TileSet` has Collision `Shape2D`s.
- `body_shape_exited(body_rid: RID, body: Node, body_shape_index: int, local_shape_index: int)`: Emitted when the collision between one of this RigidBody2D's `Shape2D`s and another `PhysicsBody2D` or `TileMap`'s `Shape2D`s ends. Requires `contact_monitor` to be set to `true` and `max_contacts_reported` to be set high enough to detect all the collisions. `TileMap`s are detected if the `TileSet` has Collision `Shape2D`s.
- `sleeping_state_changed()`: Emitted when the physics engine changes the body's sleeping state.

## Constants

- `FREEZE_MODE_STATIC = 0 [FreezeMode]`: Static body freeze mode (default). The body is not affected by gravity and forces. It can be only moved by user code and doesn't collide with other bodies along its path.
- `FREEZE_MODE_KINEMATIC = 1 [FreezeMode]`: Kinematic body freeze mode. Similar to `FREEZE_MODE_STATIC`, but collides with other bodies along its path when moved. Useful for a frozen body that needs to be animated.
- `CENTER_OF_MASS_MODE_AUTO = 0 [CenterOfMassMode]`: In this mode, the body's center of mass is calculated automatically based on its shapes. This assumes that the shapes' origins are also their center of mass.
- `CENTER_OF_MASS_MODE_CUSTOM = 1 [CenterOfMassMode]`: In this mode, the body's center of mass is set through `center_of_mass`. Defaults to the body's origin position.
- `DAMP_MODE_COMBINE = 0 [DampMode]`: In this mode, the body's damping value is added to any value set in areas or the default value.
- `DAMP_MODE_REPLACE = 1 [DampMode]`: In this mode, the body's damping value replaces any value set in areas or the default value.
- `CCD_MODE_DISABLED = 0 [CCDMode]`: Continuous collision detection disabled. This is the fastest way to detect body collisions, but can miss small, fast-moving objects.
- `CCD_MODE_CAST_RAY = 1 [CCDMode]`: Continuous collision detection enabled using raycasting. This is faster than shapecasting but less precise.
- `CCD_MODE_CAST_SHAPE = 2 [CCDMode]`: Continuous collision detection enabled using shapecasting. This is the slowest CCD method and the most precise.

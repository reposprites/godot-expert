# PhysicalBone3D (Godot 4.8)

Inherits: `PhysicsBody3D`

A physics body used to make bones in a `Skeleton3D` react to physics.

## Properties

- `angular_damp: float = 0.0`: Damps the body's rotation. By default, the body will use the `ProjectSettings.physics/3d/default_angular_damp` project setting or any value override set by an `Area3D` the body is in. Depending on `angular_damp_mode`, you can set `angular_damp` to be added to or to replace the body's damping value.
- `angular_damp_mode: int = 0`: Defines how `angular_damp` is applied.
- `angular_velocity: Vector3 = Vector3(0, 0, 0)`: The PhysicalBone3D's rotational velocity in `radians` per second.
- `body_offset: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: Sets the body's transform.
- `bounce: float = 0.0`: The body's bounciness. Values range from `0` (no bounce) to `1` (full bounciness).
- `can_sleep: bool = true`: If `true`, the body is deactivated when there is no movement, so it will not take part in the simulation until it is awakened by an external force.
- `custom_integrator: bool = false`: If `true`, the standard force integration (like gravity or damping) will be disabled for this body. Other than collision response, the body will only move as determined by the `_integrate_forces` method, if that virtual method is overridden.
- `friction: float = 1.0`: The body's friction, from `0` (frictionless) to `1` (max friction).
- `gravity_scale: float = 1.0`: This is multiplied by `ProjectSettings.physics/3d/default_gravity` to produce this body's gravity. For example, a value of `1.0` will apply normal gravity, `2.0` will apply double the gravity, and `0.5` will apply half the gravity to this body.
- `joint_offset: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: Sets the joint's transform.
- `joint_rotation: Vector3 = Vector3(0, 0, 0)`: Sets the joint's rotation in radians.
- `joint_type: int = 0`: Sets the joint type.
- `linear_damp: float = 0.0`: Damps the body's movement. By default, the body will use `ProjectSettings.physics/3d/default_linear_damp` or any value override set by an `Area3D` the body is in. Depending on `linear_damp_mode`, `linear_damp` may be added to or replace the body's damping value.
- `linear_damp_mode: int = 0`: Defines how `linear_damp` is applied.
- `linear_velocity: Vector3 = Vector3(0, 0, 0)`: The body's linear velocity in units per second. Can be used sporadically, but `don't set this every frame`, because physics may run in another thread and runs at a different granularity. Use `_integrate_forces` as your process loop for precise control of the body state.
- `mass: float = 1.0`: The body's mass.

## Methods

- `_integrate_forces(state: PhysicsDirectBodyState3D) -> void virtual`: Called during physics processing, allowing you to read and safely modify the simulation state for the object. By default, it is called before the standard force integration, but the `custom_integrator` property allows you to disable the standard force integration and do fully custom force integration for a body.
- `apply_central_impulse(impulse: Vector3) -> void`: Applies a directional impulse without affecting rotation.
- `apply_impulse(impulse: Vector3, position: Vector3 = Vector3(0, 0, 0)) -> void`: Applies a positioned impulse to the PhysicsBone3D.
- `get_bone_id() -> int const`: Returns the unique identifier of the PhysicsBone3D.
- `get_joint_rid() -> RID const` *(since 4.8)*: Returns the joint's internal `RID` from the `PhysicsServer3D`.
- `get_simulate_physics() -> bool`: Returns `true` if the PhysicsBone3D is allowed to simulate physics.
- `is_simulating_physics() -> bool`: Returns `true` if the PhysicsBone3D is currently simulating physics.

## Constants

- `DAMP_MODE_COMBINE = 0 [DampMode]`: In this mode, the body's damping value is added to any value set in areas or the default value.
- `DAMP_MODE_REPLACE = 1 [DampMode]`: In this mode, the body's damping value replaces any value set in areas or the default value.
- `JOINT_TYPE_NONE = 0 [JointType]`: No joint is applied to the PhysicsBone3D.
- `JOINT_TYPE_PIN = 1 [JointType]`: A pin joint is applied to the PhysicsBone3D.
- `JOINT_TYPE_CONE = 2 [JointType]`: A cone joint is applied to the PhysicsBone3D.
- `JOINT_TYPE_HINGE = 3 [JointType]`: A hinge joint is applied to the PhysicsBone3D.
- `JOINT_TYPE_SLIDER = 4 [JointType]`: A slider joint is applied to the PhysicsBone3D.
- `JOINT_TYPE_6DOF = 5 [JointType]`: A 6 degrees of freedom joint is applied to the PhysicsBone3D.

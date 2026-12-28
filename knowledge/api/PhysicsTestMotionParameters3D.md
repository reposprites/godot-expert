# PhysicsTestMotionParameters3D (Godot 4.8)

Inherits: `RefCounted`

Provides parameters for `PhysicsServer3D.body_test_motion`.

## Properties

- `collide_separation_ray: bool = false`: If set to `true`, shapes of type `PhysicsServer3D.SHAPE_SEPARATION_RAY` are used to detect collisions and can stop the motion. Can be useful when snapping to the ground.
- `exclude_bodies: RID[] = []`: Optional array of body `RID` to exclude from collision. Use `CollisionObject3D.get_rid` to get the `RID` associated with a `CollisionObject3D`-derived node.
- `exclude_objects: int[] = []`: Optional array of object unique instance ID to exclude from collision. See `Object.get_instance_id`.
- `from: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: Transform in global space where the motion should start. Usually set to `Node3D.global_transform` for the current body's transform.
- `margin: float = 0.001`: Increases the size of the shapes involved in the collision detection.
- `max_collisions: int = 1`: Maximum number of returned collisions, between `1` and `32`. Always returns the deepest detected collisions.
- `motion: Vector3 = Vector3(0, 0, 0)`: Motion vector to define the length and direction of the motion to test.
- `recovery_as_collision: bool = false`: If set to `true`, any depenetration from the recovery phase is reported as a collision; this is used e.g. by `CharacterBody3D` for improving floor detection during floor snapping.

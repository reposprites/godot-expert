# SpringArm3D (Godot 4.8)

Inherits: `Node3D`

A 3D raycast that dynamically moves its children near the collision point.

## Properties

- `collision_mask: int = 1`: The layers against which the collision check will be done. See `Collision layers and masks` in the documentation for more information.
- `margin: float = 0.01`: When the collision check is made, a candidate length for the SpringArm3D is given.
- `shape: Shape3D`: The `Shape3D` to use for the SpringArm3D.
- `spring_length: float = 1.0`: The maximum extent of the SpringArm3D. This is used as a length for both the ray and the shape cast used internally to calculate the desired position of the SpringArm3D's child nodes.

## Methods

- `add_excluded_object(RID: RID) -> void`: Adds the `PhysicsBody3D` object with the given `RID` to the list of `PhysicsBody3D` objects excluded from the collision check.
- `clear_excluded_objects() -> void`: Clears the list of `PhysicsBody3D` objects excluded from the collision check.
- `get_hit_length() -> float`: Returns the spring arm's current length.
- `remove_excluded_object(RID: RID) -> bool`: Removes the given `RID` from the list of `PhysicsBody3D` objects excluded from the collision check.

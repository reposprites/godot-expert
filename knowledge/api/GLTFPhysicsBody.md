# GLTFPhysicsBody (Godot 4.8)

Inherits: `Resource`
New in 4.1

Represents a glTF physics body.

## Properties

- `angular_velocity: Vector3 = Vector3(0, 0, 0)`: The angular velocity of the physics body, in radians per second. This is only used when the body type is "rigid" or "vehicle".
- `body_type: String = "rigid"`: The type of the body.
- `center_of_mass: Vector3 = Vector3(0, 0, 0)` *(since 4.2)*: The center of mass of the body, in meters. This is in local space relative to the body. By default, the center of the mass is the body's origin.
- `inertia_diagonal: Vector3 = Vector3(0, 0, 0)` *(since 4.3)*: The inertia strength of the physics body, in kilogram meter squared (kg⋅m²). This represents the inertia around the principle axes, the diagonal of the inertia tensor matrix. This is only used when the body type is "rigid" or "vehicle".
- `inertia_orientation: Quaternion = Quaternion(0, 0, 0, 1)` *(since 4.3)*: The inertia orientation of the physics body. This defines the rotation of the inertia's principle axes relative to the object's local axes. This is only used when the body type is "rigid" or "vehicle" and `inertia_diagonal` is set to a non-zero value.
- `inertia_tensor: Basis = Basis(0, 0, 0, 0, 0, 0, 0, 0, 0)` **deprecated** : The inertia tensor of the physics body, in kilogram meter squared (kg⋅m²). This is only used when the body type is "rigid" or "vehicle".
- `linear_velocity: Vector3 = Vector3(0, 0, 0)`: The linear velocity of the physics body, in meters per second. This is only used when the body type is "rigid" or "vehicle".
- `mass: float = 1.0`: The mass of the physics body, in kilograms. This is only used when the body type is "rigid" or "vehicle".

## Methods

- `from_dictionary(dictionary: Dictionary) -> GLTFPhysicsBody static`: Creates a new GLTFPhysicsBody instance by parsing the given `Dictionary` in the `OMI_physics_body` glTF extension format.
- `from_node(body_node: CollisionObject3D) -> GLTFPhysicsBody static`: Creates a new GLTFPhysicsBody instance from the given Godot `CollisionObject3D` node.
- `to_dictionary() -> Dictionary const`: Serializes this GLTFPhysicsBody instance into a `Dictionary`. It will be in the format expected by the `OMI_physics_body` glTF extension.
- `to_node() -> CollisionObject3D const`: Converts this GLTFPhysicsBody instance into a Godot `CollisionObject3D` node.

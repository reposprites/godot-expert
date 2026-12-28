# GLTFPhysicsShape (Godot 4.8)

Inherits: `Resource`
New in 4.1

Represents a glTF physics shape.

## Properties

- `height: float = 2.0`: The height of the shape, in meters. This is only used when the shape type is `"capsule"` or `"cylinder"`. This value should not be negative, and for `"capsule"` it should be at least twice the radius.
- `importer_mesh: ImporterMesh`: The `ImporterMesh` resource of the shape. This is only used when the shape type is `"convex"` (convex hull) or `"trimesh"` (concave trimesh).
- `is_trigger: bool = false`: If `true`, indicates that this shape is a trigger. For Godot, this means that the shape should be a child of an `Area3D` node.
- `mesh_index: int = -1`: The index of the shape's mesh in the glTF file. This is only used when the shape type is `"convex"` (convex hull) or `"trimesh"` (concave trimesh).
- `radius: float = 0.5`: The radius of the shape, in meters. This is only used when the shape type is `"capsule"`, `"cylinder"`, or `"sphere"`. This value should not be negative.
- `shape_type: String = ""`: The type of shape this shape represents. Valid values are `"box"`, `"capsule"`, `"cylinder"`, `"sphere"`, `"convex"`, and `"trimesh"`.
- `size: Vector3 = Vector3(1, 1, 1)`: The size of the shape, in meters. This is only used when the shape type is `"box"`, and it represents the `"diameter"` of the box. This value should not be negative.

## Methods

- `from_dictionary(dictionary: Dictionary) -> GLTFPhysicsShape static`: Creates a new GLTFPhysicsShape instance by parsing the given `Dictionary`.
- `from_node(shape_node: CollisionShape3D) -> GLTFPhysicsShape static`: Creates a new GLTFPhysicsShape instance from the given Godot `CollisionShape3D` node.
- `from_resource(shape_resource: Shape3D) -> GLTFPhysicsShape static` *(since 4.3)*: Creates a new GLTFPhysicsShape instance from the given Godot `Shape3D` resource.
- `to_dictionary() -> Dictionary const`: Serializes this GLTFPhysicsShape instance into a `Dictionary` in the format defined by `OMI_physics_shape`.
- `to_node(cache_shapes: bool = false) -> CollisionShape3D`: Converts this GLTFPhysicsShape instance into a Godot `CollisionShape3D` node.
- `to_resource(cache_shapes: bool = false) -> Shape3D` *(since 4.3)*: Converts this GLTFPhysicsShape instance into a Godot `Shape3D` resource.

# GLTFMesh (Godot 4.8)

Inherits: `Resource`

GLTFMesh represents a glTF mesh.

## Properties

- `blend_weights: PackedFloat32Array = PackedFloat32Array()`: An array of floats representing the blend weights of the mesh.
- `instance_materials: Material[] = []`: An array of Material objects representing the materials used in the mesh.
- `mesh: ImporterMesh`: The `ImporterMesh` object representing the mesh itself.
- `original_name: String = ""` *(since 4.3)*: The original name of the mesh.

## Methods

- `get_additional_data(extension_name: StringName) -> Variant` *(since 4.3)*: Gets additional arbitrary data in this `GLTFMesh` instance. This can be used to keep per-node state data in `GLTFDocumentExtension` classes, which is important because they are stateless.
- `set_additional_data(extension_name: StringName, additional_data: Variant) -> void` *(since 4.3)*: Sets additional arbitrary data in this `GLTFMesh` instance. This can be used to keep per-node state data in `GLTFDocumentExtension` classes, which is important because they are stateless.

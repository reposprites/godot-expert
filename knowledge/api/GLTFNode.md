# GLTFNode (Godot 4.8)

Inherits: `Resource`

glTF node class.

## Properties

- `camera: int = -1`: If this glTF node is a camera, the index of the `GLTFCamera` in the `GLTFState` that describes the camera's properties. If `-1`, this node is not a camera.
- `children: PackedInt32Array = PackedInt32Array()`: The indices of the child nodes in the `GLTFState`. If this glTF node has no children, this will be an empty array.
- `height: int = -1`: How deep into the node hierarchy this node is. A root node will have a height of 0, its children will have a height of 1, and so on. If -1, the height has not been calculated.
- `light: int = -1`: If this glTF node is a light, the index of the `GLTFLight` in the `GLTFState` that describes the light's properties. If -1, this node is not a light.
- `mesh: int = -1`: If this glTF node is a mesh, the index of the `GLTFMesh` in the `GLTFState` that describes the mesh's properties. If -1, this node is not a mesh.
- `original_name: String = ""` *(since 4.3)*: The original name of the node.
- `parent: int = -1`: The index of the parent node in the `GLTFState`. If -1, this node is a root node.
- `position: Vector3 = Vector3(0, 0, 0)`: The position of the glTF node relative to its parent.
- `rotation: Quaternion = Quaternion(0, 0, 0, 1)`: The rotation of the glTF node relative to its parent.
- `scale: Vector3 = Vector3(1, 1, 1)`: The scale of the glTF node relative to its parent.
- `skeleton: int = -1`: If this glTF node has a skeleton, the index of the `GLTFSkeleton` in the `GLTFState` that describes the skeleton's properties. If -1, this node does not have a skeleton.
- `skin: int = -1`: If this glTF node has a skin, the index of the `GLTFSkin` in the `GLTFState` that describes the skin's properties. If -1, this node does not have a skin.
- `visible: bool = true` *(since 4.5)*: If `true`, the GLTF node is visible. If `false`, the GLTF node is not visible. This is converted to the `Node3D.visible` property in the Godot scene, and is exported to `KHR_node_visibility` when `false`.
- `xform: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: The transform of the glTF node relative to its parent. This property is usually unused since the position, rotation, and scale properties are preferred.

## Methods

- `append_child_index(child_index: int) -> void` *(since 4.4)*: Appends the given child node index to the `children` array.
- `get_additional_data(extension_name: StringName) -> Variant`: Gets additional arbitrary data in this `GLTFNode` instance. This can be used to keep per-node state data in `GLTFDocumentExtension` classes, which is important because they are stateless.
- `get_scene_node_path(gltf_state: GLTFState, handle_skeletons: bool = true) -> NodePath` *(since 4.4)*: Returns the `NodePath` that this GLTF node will have in the Godot scene tree after being imported. This is useful when importing glTF object model pointers with `GLTFObjectModelProperty`, for handling extensions such as `KHR_animation_pointer` or `KHR_interactivity`.
- `set_additional_data(extension_name: StringName, additional_data: Variant) -> void`: Sets additional arbitrary data in this `GLTFNode` instance. This can be used to keep per-node state data in `GLTFDocumentExtension` classes, which is important because they are stateless.

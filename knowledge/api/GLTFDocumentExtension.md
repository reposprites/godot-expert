# GLTFDocumentExtension (Godot 4.8)

Inherits: `Resource`

`GLTFDocument` extension class.

## Methods

- `_convert_scene_node(state: GLTFState, gltf_node: GLTFNode, scene_node: Node) -> void virtual`: Part of the export process. This method is run after `_export_preflight` and before `_export_post_convert`.
- `_export_get_property_list(root_node: Node) -> Dictionary[] virtual` *(since 4.7)*: Runs prior to the export process. This method is run before `_export_preflight` when exporting a scene from the editor, or it may not be run at all in other situations.
- `_export_node(state: GLTFState, gltf_node: GLTFNode, json: Dictionary, node: Node) -> int virtual`: Part of the export process. This method is run after `_get_saveable_image_formats` and before `_export_post`. If this `GLTFDocumentExtension` is used for exporting images, this runs after `_serialize_texture_json`.
- `_export_object_model_property(state: GLTFState, node_path: NodePath, godot_node: Node, gltf_node_index: int, target_object: Object, target_depth: int) -> GLTFObjectModelProperty virtual` *(since 4.4)*: Part of the export process. Allows GLTFDocumentExtension classes to provide mappings for properties of nodes in the Godot scene tree, to JSON pointers to glTF properties, as defined by the glTF object model.
- `_export_post(state: GLTFState) -> int virtual`: Part of the export process. This method is run last, after all other parts of the export process.
- `_export_post_convert(state: GLTFState, root: Node) -> int virtual` *(since 4.4)*: Part of the export process. This method is run after `_convert_scene_node` and before `_export_preserialize`.
- `_export_preflight(state: GLTFState, root: Node) -> int virtual`: Part of the export process. This method is run first, before all other parts of the export process.
- `_export_preserialize(state: GLTFState) -> int virtual` *(since 4.2)*: Part of the export process. This method is run after `_export_post_convert` and before `_get_saveable_image_formats`.
- `_generate_scene_node(state: GLTFState, gltf_node: GLTFNode, scene_parent: Node) -> Node3D virtual`: Part of the import process. This method is run after `_import_pre_generate` and before `_import_node`.
- `_get_image_file_extension() -> String virtual` *(since 4.2)*: Returns the file extension to use for saving image data into, for example, `".png"`. If defined, when this extension is used to handle images, and the images are saved to a separate file, the image bytes will be copied to a file with this extension. If this is set, there should be a `ResourceImporter` class able to import the file. If not defined or empty, Godot will save the image into a PNG file.
- `_get_saveable_image_formats() -> PackedStringArray virtual` *(since 4.2)*: Part of the export process. This method is run after `_convert_scene_node` and before `_export_node`.
- `_get_supported_extensions() -> PackedStringArray virtual`: Part of the import process. This method is run after `_import_preflight` and before `_parse_node_extensions`.
- `_import_node(state: GLTFState, gltf_node: GLTFNode, json: Dictionary, node: Node) -> int virtual`: Part of the import process. This method is run after `_generate_scene_node` and before `_import_post`.
- `_import_object_model_property(state: GLTFState, split_json_pointer: PackedStringArray, partial_paths: NodePath[]) -> GLTFObjectModelProperty virtual` *(since 4.4)*: Part of the import process. Allows GLTFDocumentExtension classes to provide mappings for JSON pointers to glTF properties, as defined by the glTF object model, to properties of nodes in the Godot scene tree.
- `_import_post(state: GLTFState, root: Node) -> int virtual`: Part of the import process. This method is run last, after all other parts of the import process.
- `_import_post_parse(state: GLTFState) -> int virtual`: Part of the import process. This method is run after `_parse_node_extensions` and before `_import_pre_generate`.
- `_import_pre_generate(state: GLTFState) -> int virtual` *(since 4.4)*: Part of the import process. This method is run after `_import_post_parse` and before `_generate_scene_node`.
- `_import_preflight(state: GLTFState, extensions: PackedStringArray) -> int virtual`: Part of the import process. This method is run first, before all other parts of the import process.
- `_parse_image_data(state: GLTFState, image_data: PackedByteArray, mime_type: String, ret_image: Image) -> int virtual` *(since 4.1)*: Part of the import process. This method is run after `_parse_node_extensions` and before `_parse_texture_json`.
- `_parse_node_extensions(state: GLTFState, gltf_node: GLTFNode, extensions: Dictionary) -> int virtual`: Part of the import process. This method is run after `_get_supported_extensions` and before `_import_post_parse`.
- `_parse_texture_json(state: GLTFState, texture_json: Dictionary, ret_gltf_texture: GLTFTexture) -> int virtual` *(since 4.1)*: Part of the import process. This method is run after `_parse_image_data` and before `_generate_scene_node`.
- `_save_image_at_path(state: GLTFState, image: Image, file_path: String, image_format: String, lossy_quality: float) -> int virtual` *(since 4.2)*: Part of the export process. This method is run after `_get_saveable_image_formats` and before `_serialize_texture_json`.
- `_serialize_image_to_bytes(state: GLTFState, image: Image, image_dict: Dictionary, image_format: String, lossy_quality: float) -> PackedByteArray virtual` *(since 4.2)*: Part of the export process. This method is run after `_get_saveable_image_formats` and before `_serialize_texture_json`.
- `_serialize_texture_json(state: GLTFState, texture_json: Dictionary, gltf_texture: GLTFTexture, image_format: String) -> int virtual` *(since 4.2)*: Part of the export process. This method is run after `_save_image_at_path` or `_serialize_image_to_bytes`, and before `_export_node`. Note that this method only runs when this `GLTFDocumentExtension` is selected as the image exporter.

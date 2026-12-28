# VisualShader (Godot 4.8)

Inherits: `Shader`

A custom shader program with a visual editor.

## Properties

- `graph_offset: Vector2` **deprecated** This property does nothing and always equals to zero.: Deprecated.

## Methods

- `add_node(type: int, node: VisualShaderNode, position: Vector2, id: int) -> void`: Adds the specified `node` to the shader.
- `add_varying(name: String, mode: int, type: int) -> void`: Adds a new varying value node to the shader.
- `attach_node_to_frame(type: int, id: int, frame: int) -> void` *(since 4.3)*: Attaches the given node to the given frame.
- `can_connect_nodes(type: int, from_node: int, from_port: int, to_node: int, to_port: int) -> bool const`: Returns `true` if the specified nodes and ports can be connected together.
- `connect_nodes(type: int, from_node: int, from_port: int, to_node: int, to_port: int) -> int`: Connects the specified nodes and ports.
- `connect_nodes_forced(type: int, from_node: int, from_port: int, to_node: int, to_port: int) -> void`: Connects the specified nodes and ports, even if they can't be connected. Such connection is invalid and will not function properly.
- `detach_node_from_frame(type: int, id: int) -> void` *(since 4.3)*: Detaches the given node from the frame it is attached to.
- `disconnect_nodes(type: int, from_node: int, from_port: int, to_node: int, to_port: int) -> void`: Connects the specified nodes and ports.
- `get_node(type: int, id: int) -> VisualShaderNode const`: Returns the shader node instance with specified `type` and `id`.
- `get_node_connections(type: int) -> Dictionary[] const`: Returns the list of connected nodes with the specified type.
- `get_node_list(type: int) -> PackedInt32Array const`: Returns the list of all nodes in the shader with the specified type.
- `get_node_position(type: int, id: int) -> Vector2 const`: Returns the position of the specified node within the shader graph.
- `get_valid_node_id(type: int) -> int const`: Returns next valid node ID that can be added to the shader graph.
- `has_varying(name: String) -> bool const`: Returns `true` if the shader has a varying with the given `name`.
- `is_node_connection(type: int, from_node: int, from_port: int, to_node: int, to_port: int) -> bool const`: Returns `true` if the specified node and port connection exists.
- `remove_node(type: int, id: int) -> void`: Removes the specified node from the shader.
- `remove_varying(name: String) -> void`: Removes a varying value node with the given `name`. Prints an error if a node with this name is not found.
- `replace_node(type: int, id: int, new_class: StringName) -> void`: Replaces the specified node with a node of new class type.
- `set_mode(mode: int) -> void`: Sets the mode of this shader.
- `set_node_position(type: int, id: int, position: Vector2) -> void`: Sets the position of the specified node.

## Constants

- `TYPE_VERTEX = 0 [Type]`: A vertex shader, operating on vertices.
- `TYPE_FRAGMENT = 1 [Type]`: A fragment shader, operating on fragments (pixels).
- `TYPE_LIGHT = 2 [Type]`: A shader for light calculations.
- `TYPE_START = 3 [Type]`: A function for the "start" stage of particle shader.
- `TYPE_PROCESS = 4 [Type]`: A function for the "process" stage of particle shader.
- `TYPE_COLLIDE = 5 [Type]`: A function for the "collide" stage (particle collision handler) of particle shader.
- `TYPE_START_CUSTOM = 6 [Type]`: A function for the "start" stage of particle shader, with customized output.
- `TYPE_PROCESS_CUSTOM = 7 [Type]`: A function for the "process" stage of particle shader, with customized output.
- `TYPE_SKY = 8 [Type]`: A shader for 3D environment's sky.
- `TYPE_FOG = 9 [Type]`: A compute shader that runs for each froxel of the volumetric fog map.
- `TYPE_TEXTURE_BLIT = 10 [Type]` *(since 4.7)*: A shader used to process blit calls to a DrawableTexture.
- `TYPE_MAX = 11 [Type]`: Represents the size of the `Type` enum.
- `VARYING_MODE_VERTEX_TO_FRAG_LIGHT = 0 [VaryingMode]`: Varying is passed from `Vertex` function to `Fragment` and `Light` functions.
- `VARYING_MODE_FRAG_TO_LIGHT = 1 [VaryingMode]`: Varying is passed from `Fragment` function to `Light` function.
- `VARYING_MODE_MAX = 2 [VaryingMode]`: Represents the size of the `VaryingMode` enum.
- `VARYING_TYPE_FLOAT = 0 [VaryingType]`: Varying is of type [float].
- `VARYING_TYPE_INT = 1 [VaryingType]`: Varying is of type `.
- `VARYING_TYPE_UINT = 2 [VaryingType]`: Varying is of type unsigned `.
- `VARYING_TYPE_VECTOR_2D = 3 [VaryingType]`: Varying is of type `Vector2`.
- `VARYING_TYPE_VECTOR_3D = 4 [VaryingType]`: Varying is of type `Vector3`.
- `VARYING_TYPE_VECTOR_4D = 5 [VaryingType]`: Varying is of type `Vector4`.
- `VARYING_TYPE_BOOLEAN = 6 [VaryingType]`: Varying is of type `.
- `VARYING_TYPE_TRANSFORM = 7 [VaryingType]`: Varying is of type `Transform3D`.
- `VARYING_TYPE_MAX = 8 [VaryingType]`: Represents the size of the `VaryingType` enum.
- `NODE_ID_INVALID = -1`: Indicates an invalid `VisualShader` node.
- `NODE_ID_OUTPUT = 0`: Indicates an output node of `VisualShader`.

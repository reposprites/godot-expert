# VisualShaderNode (Godot 4.8)

Inherits: `Resource`

Base class for `VisualShader` nodes. Not related to scene nodes.

## Properties

- `linked_parent_graph_frame: int = -1` *(since 4.3)*: Represents the index of the frame this node is linked to. If set to `-1` the node is not linked to any frame.
- `output_port_for_preview: int = -1`: Sets the output port index which will be showed for preview. If set to `-1` no port will be open for preview.

## Methods

- `clear_default_input_values() -> void`: Clears the default input ports value.
- `get_default_input_port(type: int) -> int const` *(since 4.2)*: Returns the input port which should be connected by default when this node is created as a result of dragging a connection from an existing node to the empty space on the graph.
- `get_default_input_values() -> Array const`: Returns an `Array` containing default values for all of the input ports of the node in the form ``.
- `get_input_port_default_value(port: int) -> Variant const`: Returns the default value of the input `port`.
- `remove_input_port_default_value(port: int) -> void`: Removes the default value of the input `port`.
- `set_default_input_values(values: Array) -> void`: Sets the default input ports values using an `Array` of the form ``. For example: `[0, Vector3(0, 0, 0), 1, Vector3(0, 0, 0)]`.
- `set_input_port_default_value(port: int, value: Variant, prev_value: Variant = null) -> void`: Sets the default `value` for the selected input `port`.

## Constants

- `PORT_TYPE_SCALAR = 0 [PortType]`: Floating-point scalar. Translated to `float` type in shader code.
- `PORT_TYPE_SCALAR_INT = 1 [PortType]`: Integer scalar. Translated to `int` type in shader code.
- `PORT_TYPE_SCALAR_UINT = 2 [PortType]`: Unsigned integer scalar. Translated to `uint` type in shader code.
- `PORT_TYPE_VECTOR_2D = 3 [PortType]`: 2D vector of floating-point values. Translated to `vec2` type in shader code.
- `PORT_TYPE_VECTOR_3D = 4 [PortType]`: 3D vector of floating-point values. Translated to `vec3` type in shader code.
- `PORT_TYPE_VECTOR_4D = 5 [PortType]`: 4D vector of floating-point values. Translated to `vec4` type in shader code.
- `PORT_TYPE_BOOLEAN = 6 [PortType]`: Boolean type. Translated to `bool` type in shader code.
- `PORT_TYPE_TRANSFORM = 7 [PortType]`: Transform type. Translated to `mat4` type in shader code.
- `PORT_TYPE_SAMPLER = 8 [PortType]`: Sampler type. Translated to reference of sampler uniform in shader code. Can only be used for input ports in non-uniform nodes.
- `PORT_TYPE_MAX = 9 [PortType]`: Represents the size of the `PortType` enum.

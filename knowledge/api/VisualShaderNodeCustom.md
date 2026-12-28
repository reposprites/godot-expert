# VisualShaderNodeCustom (Godot 4.8)

Inherits: `VisualShaderNode`

Virtual class to define custom `VisualShaderNode`s for use in the Visual Shader Editor.

## Methods

- `_get_category() -> String virtual const`: Override this method to define the path to the associated custom node in the Visual Shader Editor's members dialog. The path may look like `"MyGame/MyFunctions/Noise"`.
- `_get_code(input_vars: String[], output_vars: String[], mode: int, type: int) -> String virtual const`: Override this method to define the actual shader code of the associated custom node. The shader code should be returned as a string, which can have multiple lines (the `"""` multiline string construct can be used for convenience).
- `_get_default_input_port(type: int) -> int virtual const` *(since 4.2)*: Override this method to define the input port which should be connected by default when this node is created as a result of dragging a connection from an existing node to the empty space on the graph.
- `_get_description() -> String virtual const`: Override this method to define the description of the associated custom node in the Visual Shader Editor's members dialog.
- `_get_func_code(mode: int, type: int) -> String virtual const`: Override this method to add a shader code to the beginning of each shader function (once). The shader code should be returned as a string, which can have multiple lines (the `"""` multiline string construct can be used for convenience).
- `_get_global_code(mode: int) -> String virtual const`: Override this method to add shader code on top of the global shader, to define your own standard library of reusable methods, varyings, constants, uniforms, etc. The shader code should be returned as a string, which can have multiple lines (the `"""` multiline string construct can be used for convenience).
- `_get_input_port_count() -> int virtual const`: Override this method to define the number of input ports of the associated custom node.
- `_get_input_port_default_value(port: int) -> Variant virtual const` *(since 4.2)*: Override this method to define the default value for the specified input port. Prefer use this over `VisualShaderNode.set_input_port_default_value`.
- `_get_input_port_name(port: int) -> String virtual const`: Override this method to define the names of input ports of the associated custom node. The names are used both for the input slots in the editor and as identifiers in the shader code, and are passed in the `input_vars` array in `_get_code`.
- `_get_input_port_type(port: int) -> int virtual const`: Override this method to define the returned type of each input port of the associated custom node.
- `_get_name() -> String virtual const`: Override this method to define the name of the associated custom node in the Visual Shader Editor's members dialog and graph.
- `_get_output_port_count() -> int virtual const`: Override this method to define the number of output ports of the associated custom node.
- `_get_output_port_name(port: int) -> String virtual const`: Override this method to define the names of output ports of the associated custom node. The names are used both for the output slots in the editor and as identifiers in the shader code, and are passed in the `output_vars` array in `_get_code`.
- `_get_output_port_type(port: int) -> int virtual const`: Override this method to define the returned type of each output port of the associated custom node.
- `_get_property_count() -> int virtual const` *(since 4.2)*: Override this method to define the number of the properties.
- `_get_property_default_index(index: int) -> int virtual const` *(since 4.2)*: Override this method to define the default index of the property of the associated custom node.
- `_get_property_name(index: int) -> String virtual const` *(since 4.2)*: Override this method to define the names of the property of the associated custom node.
- `_get_property_options(index: int) -> PackedStringArray virtual const` *(since 4.2)*: Override this method to define the options inside the drop-down list property of the associated custom node.
- `_get_return_icon_type() -> int virtual const`: Override this method to define the return icon of the associated custom node in the Visual Shader Editor's members dialog.
- `_is_available(mode: int, type: int) -> bool virtual const`: Override this method to prevent the node to be visible in the member dialog for the certain `mode` and/or `type`.
- `_is_highend() -> bool virtual const`: Override this method to enable the high-end mark in the Visual Shader Editor's members dialog. This should return `true` for nodes that only work when using the Forward+ and Mobile renderers.
- `get_option_index(option: int) -> int const` *(since 4.2)*: Returns the selected index of the drop-down list option within a graph. You may use this function to define the specific behavior in the `_get_code` or `_get_global_code`.

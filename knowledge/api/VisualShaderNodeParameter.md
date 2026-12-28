# VisualShaderNodeParameter (Godot 4.8)

Inherits: `VisualShaderNode`

A base type for the parameters within the visual shader graph.

## Properties

- `instance_index: int = 0` *(since 4.6)*: The index within 0-15 range, which is used to avoid clashes when shader used on multiple materials.
- `parameter_name: String = ""`: Name of the parameter, by which it can be accessed through the `ShaderMaterial` properties.
- `qualifier: int = 0`: Defines the scope of the parameter.

## Constants

- `QUAL_NONE = 0 [Qualifier]`: The parameter will be tied to the `ShaderMaterial` using this shader.
- `QUAL_GLOBAL = 1 [Qualifier]`: The parameter will use a global value, defined in Project Settings.
- `QUAL_INSTANCE = 2 [Qualifier]`: The parameter will be tied to the node with attached `ShaderMaterial` using this shader.
- `QUAL_INSTANCE_INDEX = 3 [Qualifier]` *(since 4.6)*: The parameter will be tied to the node with attached `ShaderMaterial` using this shader. Enables setting a `instance_index` property.
- `QUAL_MAX = 4 [Qualifier]`: Represents the size of the `Qualifier` enum.

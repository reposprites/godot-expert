# ShaderMaterial (Godot 4.8)

Inherits: `Material`

A material defined by a custom `Shader` program and the values of its shader parameters.

## Properties

- `shader: Shader`: The `Shader` program used to render this material.

## Methods

- `get_shader_parameter(param: StringName) -> Variant const`: Returns the current value set for this material of a uniform in the shader.
- `set_shader_parameter(param: StringName, value: Variant) -> void`: Changes the value set for this material of a uniform in the shader.

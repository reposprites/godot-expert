# Shader (Godot 4.8)

Inherits: `Resource`

A shader implemented in the Godot shading language.

## Properties

- `code: String = ""`: Returns the shader's code as the user has written it, not the full generated code used internally.

## Methods

- `get_default_texture_parameter(name: StringName, index: int = 0) -> Texture const`: Returns the texture that is set as default for the specified parameter.
- `get_mode() -> int const`: Returns the shader mode for the shader.
- `get_shader_uniform_list(get_groups: bool = false) -> Array`: Returns the list of shader uniforms that can be assigned to a `ShaderMaterial`, for use with `ShaderMaterial.set_shader_parameter` and `ShaderMaterial.get_shader_parameter`. The parameters returned are contained in dictionaries in a similar format to the ones returned by `Object.get_property_list`.
- `inspect_native_shader_code() -> void` *(since 4.4)*: Only available when running in the editor. Opens a popup that visualizes the generated shader code, including all variants and internal shader code. See also `Material.inspect_native_shader_code`.
- `set_default_texture_parameter(name: StringName, texture: Texture, index: int = 0) -> void`: Sets the default texture to be used with a texture uniform. The default is used if a texture is not set in the `ShaderMaterial`.
- `set_include_path(path: String) -> void` *(since 4.8)*: Sets the include path for this shader. Used only if the shader does not have a resource path set, for example when created by code.

## Constants

- `MODE_SPATIAL = 0 [Mode]`: Mode used to draw all 3D objects.
- `MODE_CANVAS_ITEM = 1 [Mode]`: Mode used to draw all 2D objects.
- `MODE_PARTICLES = 2 [Mode]`: Mode used to calculate particle information on a per-particle basis. Not used for drawing.
- `MODE_SKY = 3 [Mode]`: Mode used for drawing skies. Only works with shaders attached to `Sky` objects.
- `MODE_FOG = 4 [Mode]`: Mode used for setting the color and density of volumetric fog effect.
- `MODE_TEXTURE_BLIT = 5 [Mode]` *(since 4.7)*: Mode used for drawing to DrawableTexture resources via blit calls.

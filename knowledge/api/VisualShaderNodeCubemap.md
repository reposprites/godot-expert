# VisualShaderNodeCubemap (Godot 4.8)

Inherits: `VisualShaderNode`

A `Cubemap` sampling node to be used within the visual shader graph.

## Properties

- `cube_map: TextureLayered`: The `Cubemap` texture to sample when using `SOURCE_TEXTURE` as `source`.
- `source: int = 0`: Defines which source should be used for the sampling.
- `texture_type: int = 0`: Defines the type of data provided by the source texture.

## Constants

- `SOURCE_TEXTURE = 0 [Source]`: Use the `Cubemap` set via `cube_map`. If this is set to `source`, the `samplerCube` port is ignored.
- `SOURCE_PORT = 1 [Source]`: Use the `Cubemap` sampler reference passed via the `samplerCube` port. If this is set to `source`, the `cube_map` texture is ignored.
- `SOURCE_MAX = 2 [Source]`: Represents the size of the `Source` enum.
- `TYPE_DATA = 0 [TextureType]`: No hints are added to the uniform declaration.
- `TYPE_COLOR = 1 [TextureType]`: Adds `source_color` as hint to the uniform declaration for proper conversion from nonlinear sRGB encoding to linear encoding.
- `TYPE_NORMAL_MAP = 2 [TextureType]`: Adds `hint_normal` as hint to the uniform declaration, which internally converts the texture for proper usage as normal map.
- `TYPE_MAX = 3 [TextureType]`: Represents the size of the `TextureType` enum.

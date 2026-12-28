# VisualShaderNodeTexture (Godot 4.8)

Inherits: `VisualShaderNode`

Performs a 2D texture lookup within the visual shader graph.

## Properties

- `source: int = 0`: Determines the source for the lookup.
- `texture: Texture2D`: The source texture, if needed for the selected `source`.
- `texture_type: int = 0`: Specifies the type of the texture if `source` is set to `SOURCE_TEXTURE`.

## Constants

- `SOURCE_TEXTURE = 0 [Source]`: Use the texture given as an argument for this function.
- `SOURCE_SCREEN = 1 [Source]`: Use the current viewport's texture as the source.
- `SOURCE_2D_TEXTURE = 2 [Source]`: Use the texture from this shader's texture built-in (e.g. a texture of a `Sprite2D`).
- `SOURCE_2D_NORMAL = 3 [Source]`: Use the texture from this shader's normal map built-in.
- `SOURCE_DEPTH = 4 [Source]`: Use the depth texture captured during the depth prepass. Only available when the depth prepass is used (i.e. in spatial shaders and in the forward_plus or gl_compatibility renderers).
- `SOURCE_PORT = 5 [Source]`: Use the texture provided in the input port for this function.
- `SOURCE_3D_NORMAL = 6 [Source]`: Use the normal buffer captured during the depth prepass. Only available when the normal-roughness buffer is available (i.e. in spatial shaders and in the forward_plus renderer).
- `SOURCE_ROUGHNESS = 7 [Source]`: Use the roughness buffer captured during the depth prepass. Only available when the normal-roughness buffer is available (i.e. in spatial shaders and in the forward_plus renderer).
- `SOURCE_MAX = 8 [Source]`: Represents the size of the `Source` enum.
- `TYPE_DATA = 0 [TextureType]`: No hints are added to the uniform declaration.
- `TYPE_COLOR = 1 [TextureType]`: Adds `source_color` as hint to the uniform declaration for proper conversion from nonlinear sRGB encoding to linear encoding.
- `TYPE_NORMAL_MAP = 2 [TextureType]`: Adds `hint_normal` as hint to the uniform declaration, which internally converts the texture for proper usage as normal map.
- `TYPE_MAX = 3 [TextureType]`: Represents the size of the `TextureType` enum.

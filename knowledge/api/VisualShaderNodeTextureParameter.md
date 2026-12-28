# VisualShaderNodeTextureParameter (Godot 4.8)

Inherits: `VisualShaderNodeParameter`

Performs a uniform texture lookup within the visual shader graph.

## Properties

- `color_default: int = 0`: Sets the default color if no texture is assigned to the uniform.
- `texture_filter: int = 0`: Sets the texture filtering mode.
- `texture_repeat: int = 0`: Sets the texture repeating mode.
- `texture_source: int = 0`: Sets the texture source mode. Used for reading from the screen, depth, or normal_roughness texture.
- `texture_type: int = 0`: Defines the type of data provided by the source texture.

## Constants

- `TYPE_DATA = 0 [TextureType]`: No hints are added to the uniform declaration.
- `TYPE_COLOR = 1 [TextureType]`: Adds `source_color` as hint to the uniform declaration for proper conversion from nonlinear sRGB encoding to linear encoding.
- `TYPE_NORMAL_MAP = 2 [TextureType]`: Adds `hint_normal` as hint to the uniform declaration, which internally converts the texture for proper usage as normal map.
- `TYPE_ANISOTROPY = 3 [TextureType]`: Adds `hint_anisotropy` as hint to the uniform declaration to use for a flowmap.
- `TYPE_MAX = 4 [TextureType]`: Represents the size of the `TextureType` enum.
- `COLOR_DEFAULT_WHITE = 0 [ColorDefault]`: Defaults to fully opaque white color.
- `COLOR_DEFAULT_BLACK = 1 [ColorDefault]`: Defaults to fully opaque black color.
- `COLOR_DEFAULT_TRANSPARENT = 2 [ColorDefault]`: Defaults to fully transparent black color.
- `COLOR_DEFAULT_MAX = 3 [ColorDefault]`: Represents the size of the `ColorDefault` enum.
- `FILTER_DEFAULT = 0 [TextureFilter]`: Sample the texture using the filter determined by the node this shader is attached to.
- `FILTER_NEAREST = 1 [TextureFilter]`: The texture filter reads from the nearest pixel only. This makes the texture look pixelated from up close, and grainy from a distance (due to mipmaps not being sampled).
- `FILTER_LINEAR = 2 [TextureFilter]`: The texture filter blends between the nearest 4 pixels. This makes the texture look smooth from up close, and grainy from a distance (due to mipmaps not being sampled).
- `FILTER_NEAREST_MIPMAP = 3 [TextureFilter]`: The texture filter reads from the nearest pixel and blends between the nearest 2 mipmaps (or uses the nearest mipmap if `ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter` is `true`). This makes the texture look pixelated from up close, and smooth from a distance.
- `FILTER_LINEAR_MIPMAP = 4 [TextureFilter]`: The texture filter blends between the nearest 4 pixels and between the nearest 2 mipmaps (or uses the nearest mipmap if `ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter` is `true`). This makes the texture look smooth from up close, and smooth from a distance.
- `FILTER_NEAREST_MIPMAP_ANISOTROPIC = 5 [TextureFilter]`: The texture filter reads from the nearest pixel and blends between 2 mipmaps (or uses the nearest mipmap if `ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter` is `true`) based on the angle between the surface and the camera view. This makes the texture look pixelated from up close, and smooth from a distance. Anisotropic filtering improves texture quality on surfaces that are almost in line with the camera, but is slightly slower. The anisotropic filtering level can be changed by adjusting `ProjectSettings.rendering/textures/default_filters/anisotropic_filtering_level`.
- `FILTER_LINEAR_MIPMAP_ANISOTROPIC = 6 [TextureFilter]`: The texture filter blends between the nearest 4 pixels and blends between 2 mipmaps (or uses the nearest mipmap if `ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter` is `true`) based on the angle between the surface and the camera view. This makes the texture look smooth from up close, and smooth from a distance. Anisotropic filtering improves texture quality on surfaces that are almost in line with the camera, but is slightly slower. The anisotropic filtering level can be changed by adjusting `ProjectSettings.rendering/textures/default_filters/anisotropic_filtering_level`.
- `FILTER_MAX = 7 [TextureFilter]`: Represents the size of the `TextureFilter` enum.
- `REPEAT_DEFAULT = 0 [TextureRepeat]`: Sample the texture using the repeat mode determined by the node this shader is attached to.
- `REPEAT_ENABLED = 1 [TextureRepeat]`: Texture will repeat normally.
- `REPEAT_DISABLED = 2 [TextureRepeat]`: Texture will not repeat.
- `REPEAT_MAX = 3 [TextureRepeat]`: Represents the size of the `TextureRepeat` enum.
- `SOURCE_NONE = 0 [TextureSource]`: The texture source is not specified in the shader.
- `SOURCE_SCREEN = 1 [TextureSource]`: The texture source is the screen texture which captures all opaque objects drawn this frame.
- `SOURCE_DEPTH = 2 [TextureSource]`: The texture source is the depth texture from the depth prepass.
- `SOURCE_NORMAL_ROUGHNESS = 3 [TextureSource]`: The texture source is the normal-roughness buffer from the depth prepass.
- `SOURCE_MAX = 4 [TextureSource]`: Represents the size of the `TextureSource` enum.

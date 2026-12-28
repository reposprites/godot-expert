# RenderSceneBuffersConfiguration (Godot 4.8)

Inherits: `RefCounted`
New in 4.2

Configuration object used to setup a `RenderSceneBuffers` object.

## Properties

- `anisotropic_filtering_level: int = 2` *(since 4.4)*: Level of the anisotropic filter.
- `fsr_sharpness: float = 0.0`: FSR Sharpness applicable if FSR upscaling is used.
- `internal_size: Vector2i = Vector2i(0, 0)`: The size of the 3D render buffer used for rendering.
- `msaa_3d: int = 0`: The MSAA mode we're using for 3D rendering.
- `render_target: RID = RID()`: The render target associated with these buffer.
- `scaling_3d_mode: int = 255`: The requested scaling mode with which we upscale/downscale if `internal_size` and `target_size` are not equal.
- `screen_space_aa: int = 0`: The requested screen space AA applied in post processing.
- `target_size: Vector2i = Vector2i(0, 0)`: The target (upscale) size if scaling is used.
- `texture_mipmap_bias: float = 0.0`: Bias applied to mipmaps.
- `view_count: int = 1`: The number of views we're rendering.

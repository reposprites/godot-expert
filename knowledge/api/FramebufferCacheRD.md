# FramebufferCacheRD (Godot 4.8)

Inherits: `Object`
New in 4.3

Framebuffer cache manager for Rendering Device based renderers.

## Methods

- `get_cache_multipass(textures: RID[], passes: RDFramebufferPass[], views: int) -> RID static`: Creates, or obtains a cached, framebuffer. `textures` lists textures accessed. `passes` defines the subpasses and texture allocation, if left empty a single pass is created and textures are allocated depending on their usage flags. `views` defines the number of views used when rendering.

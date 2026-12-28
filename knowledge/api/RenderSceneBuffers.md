# RenderSceneBuffers (Godot 4.8)

Inherits: `RefCounted`
New in 4.2

Abstract scene buffers object, created for each viewport for which 3D rendering is done.

## Methods

- `configure(config: RenderSceneBuffersConfiguration) -> void`: This method is called by the rendering server when the associated viewport's configuration is changed. It will discard the old buffers and recreate the internal buffers used.

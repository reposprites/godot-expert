# RenderData (Godot 4.8)

Inherits: `Object`
New in 4.3

Abstract render data object, holds frame data related to rendering a single frame of a viewport.

## Methods

- `get_camera_attributes() -> RID const`: Returns the `RID` of the camera attributes object in the `RenderingServer` being used to render this viewport.
- `get_environment() -> RID const`: Returns the `RID` of the environment object in the `RenderingServer` being used to render this viewport.
- `get_render_scene_buffers() -> RenderSceneBuffers const`: Returns the `RenderSceneBuffers` object managing the scene buffers for rendering this viewport.
- `get_render_scene_data() -> RenderSceneData const`: Returns the `RenderSceneData` object managing this frames scene data.

# RenderSceneData (Godot 4.8)

Inherits: `Object`
New in 4.3

Abstract render data object, holds scene data related to rendering a single frame of a viewport.

## Methods

- `get_cam_projection() -> Projection const`: Returns the camera projection used to render this frame.
- `get_cam_transform() -> Transform3D const`: Returns the camera transform used to render this frame.
- `get_uniform_buffer() -> RID const`: Return the `RID` of the uniform buffer containing the scene data as a UBO.
- `get_view_count() -> int const`: Returns the number of views being rendered.
- `get_view_eye_offset(view: int) -> Vector3 const`: Returns the eye offset per view used to render this frame. This is the offset between our camera transform and the eye transform.
- `get_view_projection(view: int) -> Projection const`: Returns the view projection per view used to render this frame.

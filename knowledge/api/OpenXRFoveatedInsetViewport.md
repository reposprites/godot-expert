# OpenXRFoveatedInsetViewport (Godot 4.8)

Inherits: `SubViewport`
New in 4.8

This viewport is used for rendering our foveated inset.

## Properties

- `process_priority: int = 99999`
- `render_target_update_mode: int = 0`

## Methods

- `get_xr_camera3d() -> XRCamera3D const`: Returns the `XRCamera3D` node used for rendering the foveated inset.
- `get_xr_origin3d() -> XROrigin3D const`: Returns the `XROrigin3D` node used for tracking the foveated inset. Our built-in logic handles positioning this node. It will copy the position and orientation of the `XROrigin3D` node marked as current.

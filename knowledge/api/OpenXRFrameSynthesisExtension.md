# OpenXRFrameSynthesisExtension (Godot 4.8)

Inherits: `OpenXRExtensionWrapper`
New in 4.6

The OpenXR Frame synthesis extension allows for advanced reprojection at low(er) framerates.

## Properties

- `enabled: bool = false`: Enable frame synthesis. When `true` motion vector and depth data is provided to the XR runtime.
- `relax_frame_interval: bool = false`: If `true` this informs the XR runtime we will be providing frames at a greatly reduced rate. Enable this when you expect your application to run at low framerates and wish to inject multiple reprojected frames.

## Methods

- `is_available() -> bool const`: Returns `true` if frame synthesis is enabled in the project settings and the current XR runtime supports frame synthesis. The value returned will only be valid once OpenXR has been initialized.
- `skip_next_frame() -> void`: Queues the next frame to be skipped when supplying motion vector and depth data. Call this after teleporting your player or a similar action has moved the player to prevent incorrect reprojection results due to this movement.

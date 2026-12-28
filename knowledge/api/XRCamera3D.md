# XRCamera3D (Godot 4.8)

Inherits: `Camera3D`

A camera node which automatically positions itself based on XR tracking data.

## Properties

- `physics_interpolation_mode: int = 2` *(since 4.4)*
- `process_mode: int = 3` *(since 4.8)*
- `tracker: StringName = &"head"` *(since 4.8)*: The name of the camera tracker we're bound to. Which trackers are available is not known during design time.

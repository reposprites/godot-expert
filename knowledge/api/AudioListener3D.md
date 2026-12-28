# AudioListener3D (Godot 4.8)

Inherits: `Node3D`

Overrides the location sounds are heard from.

## Properties

- `doppler_tracking: int = 0` *(since 4.5)*: If not `DOPPLER_TRACKING_DISABLED`, this listener will simulate the `Doppler effect` for objects changed in particular `_process` methods.

## Methods

- `clear_current() -> void`: Disables the listener to use the current camera's listener instead.
- `get_listener_transform() -> Transform3D const`: Returns the listener's global orthonormalized `Transform3D`.
- `is_current() -> bool const`: Returns `true` if the listener was made current using `make_current`, `false` otherwise.
- `make_current() -> void`: Enables the listener. This will override the current camera's listener.

## Constants

- `DOPPLER_TRACKING_DISABLED = 0 [DopplerTracking]` *(since 4.5)*: Disables `Doppler effect` simulation (default).
- `DOPPLER_TRACKING_IDLE_STEP = 1 [DopplerTracking]` *(since 4.5)*: Simulate `Doppler effect` by tracking positions of objects that are changed in `_process`. Changes in the relative velocity of this listener compared to those objects affect how audio is perceived (changing the audio's `AudioStreamPlayer3D.pitch_scale`).
- `DOPPLER_TRACKING_PHYSICS_STEP = 2 [DopplerTracking]` *(since 4.5)*: Simulate `Doppler effect` by tracking positions of objects that are changed in `_physics_process`. Changes in the relative velocity of this listener compared to those objects affect how audio is perceived (changing the audio's `AudioStreamPlayer3D.pitch_scale`).

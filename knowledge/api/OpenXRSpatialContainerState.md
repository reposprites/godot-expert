# OpenXRSpatialContainerState (Godot 4.8)

Inherits: `RefCounted`
New in 4.8

An object representing the state of an OpenXR spatial container.

## Methods

- `get_bounds_mode() -> int const`: Returns the current bounds mode of the spatial container.
- `is_interactable() -> bool const`: Returns the current interactability of the spatial container.
- `is_visible() -> bool const`: Returns the current visibility state of the spatial container.

## Constants

- `BOUNDS_MODE_BOUNDED = 0 [BoundsMode]`: The spatial container is in bounded mode.
- `BOUNDS_MODE_IMMERSIVE = 1 [BoundsMode]`: The spatial container is in immersive mode.

# XROrigin3D (Godot 4.8)

Inherits: `Node3D`

The origin point in AR/VR.

## Properties

- `current: bool = false`: If `true`, this origin node is currently being used by the `XRServer`. Only one origin point can be used at a time.
- `world_scale: float = 1.0`: The scale of the game world compared to the real world. This is the same as `XRServer.world_scale`. By default, most AR/VR platforms assume that 1 game unit corresponds to 1 real world meter.

# FogVolume (Godot 4.8)

Inherits: `VisualInstance3D`

A region that contributes to the default volumetric fog from the world environment.

## Properties

- `material: Material`: The `Material` used by the `FogVolume`. Can be either a built-in `FogMaterial` or a custom `ShaderMaterial`.
- `shape: int = 3`: The shape of the `FogVolume`. This can be set to either `RenderingServer.FOG_VOLUME_SHAPE_ELLIPSOID`, `RenderingServer.FOG_VOLUME_SHAPE_CONE`, `RenderingServer.FOG_VOLUME_SHAPE_CYLINDER`, `RenderingServer.FOG_VOLUME_SHAPE_BOX` or `RenderingServer.FOG_VOLUME_SHAPE_WORLD`.
- `size: Vector3 = Vector3(2, 2, 2)`: The size of the `FogVolume` when `shape` is `RenderingServer.FOG_VOLUME_SHAPE_ELLIPSOID`, `RenderingServer.FOG_VOLUME_SHAPE_CONE`, `RenderingServer.FOG_VOLUME_SHAPE_CYLINDER` or `RenderingServer.FOG_VOLUME_SHAPE_BOX`.

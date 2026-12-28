# WorldEnvironment (Godot 4.8)

Inherits: `Node`

Default environment properties for the entire scene (post-processing effects, lighting and background settings).

## Properties

- `camera_attributes: CameraAttributes`: The default `CameraAttributes` resource to use if none set on the `Camera3D`.
- `compositor: Compositor` *(since 4.3)*: The default `Compositor` resource to use if none set on the `Camera3D`.
- `environment: Environment`: The `Environment` resource used by this `WorldEnvironment`, defining the default properties.

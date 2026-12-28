# World3D (Godot 4.8)

Inherits: `Resource`

A resource that holds all components of a 3D world, such as a visual scenario and a physics space.

## Properties

- `camera_attributes: CameraAttributes`: The default `CameraAttributes` resource to use if none set on the `Camera3D`.
- `direct_space_state: PhysicsDirectSpaceState3D`: Direct access to the world's physics 3D space state. Used for querying current and potential collisions. When using multi-threaded physics, access is limited to `Node._physics_process` in the main thread.
- `environment: Environment`: The World3D's `Environment`.
- `fallback_environment: Environment`: The World3D's fallback environment will be used if `environment` fails or is missing.
- `navigation_map: RID`: The `RID` of this world's navigation map. Used by the `NavigationServer3D`.
- `scenario: RID`: The World3D's visual scenario.
- `space: RID`: The World3D's physics space.

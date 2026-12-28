# World2D (Godot 4.8)

Inherits: `Resource`

A resource that holds all components of a 2D world, such as a canvas and a physics space.

## Properties

- `canvas: RID`: The `RID` of this world's canvas resource. Used by the `RenderingServer` for 2D drawing.
- `direct_space_state: PhysicsDirectSpaceState2D`: Direct access to the world's physics 2D space state. Used for querying current and potential collisions. When using multi-threaded physics, access is limited to `Node._physics_process` in the main thread.
- `navigation_map: RID`: The `RID` of this world's navigation map. Used by the `NavigationServer2D`.
- `space: RID`: The `RID` of this world's physics space resource. Used by the `PhysicsServer2D` for 2D physics, treating it as both a space and an area.

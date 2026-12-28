# NavigationObstacle3D (Godot 4.8)

Inherits: `Node3D`

3D obstacle used to affect navigation mesh baking or constrain velocities of avoidance controlled agents.

## Properties

- `affect_navigation_mesh: bool = false` *(since 4.3)*: If enabled and parsed in a navigation mesh baking process the obstacle will discard source geometry inside its `vertices` and `height` defined shape.
- `avoidance_enabled: bool = true` *(since 4.1)*: If `true` the obstacle affects avoidance using agents.
- `avoidance_layers: int = 1` *(since 4.1)*: A bitfield determining the avoidance layers for this obstacle. Agents with a matching bit on the their avoidance mask will avoid this obstacle.
- `carve_navigation_mesh: bool = false` *(since 4.3)*: If enabled the obstacle vertices will carve into the baked navigation mesh with the shape unaffected by additional offsets (e.g. agent radius).
- `height: float = 1.0` *(since 4.1)*: Sets the obstacle height used in 2D avoidance. 2D avoidance using agents ignore obstacles that are below or above them.
- `radius: float = 0.0`: Sets the avoidance radius for the obstacle.
- `use_3d_avoidance: bool = false` *(since 4.1)*: If `true` the obstacle affects 3D avoidance using agents with obstacle `radius`.
- `velocity: Vector3 = Vector3(0, 0, 0)` *(since 4.1)*: The wanted velocity for the obstacle, used by other agents to better predict the obstacle if it is moved with a velocity regularly (every frame), instead of warped to a new position.
- `vertices: PackedVector3Array = PackedVector3Array()` *(since 4.1)*: The outline vertices of the obstacle. If the vertices are winded in clockwise order, agents will be pushed in by the obstacle, otherwise they will be pushed out. Outlines cannot be crossed or overlap. If the obstacle is warped to a new position, agents cannot predict this movement and may get trapped inside the obstacle.

## Methods

- `get_avoidance_layer_value(layer_number: int) -> bool const` *(since 4.1)*: Returns whether or not the specified layer of the `avoidance_layers` bitmask is enabled, given a `layer_number` between 1 and 32.
- `get_navigation_map() -> RID const`: Returns the `RID` of the navigation map for this NavigationObstacle node. This function returns always the map set on the NavigationObstacle node and not the map of the abstract obstacle on the NavigationServer. If the obstacle map is changed directly with the NavigationServer API the NavigationObstacle node will not be aware of the map change. Use `set_navigation_map` to change the navigation map for the NavigationObstacle and also update the obstacle on the NavigationServer.
- `get_rid() -> RID const`: Returns the `RID` of this obstacle on the `NavigationServer3D`.
- `set_avoidance_layer_value(layer_number: int, value: bool) -> void` *(since 4.1)*: Based on `value`, enables or disables the specified layer in the `avoidance_layers` bitmask, given a `layer_number` between 1 and 32.
- `set_navigation_map(navigation_map: RID) -> void`: Sets the `RID` of the navigation map this NavigationObstacle node should use and also updates the `obstacle` on the NavigationServer.

## Removed (do NOT use, old AI training data may still suggest these)

- `estimate_radius: bool = true` (last seen in 4.0)

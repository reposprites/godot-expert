# NavigationRegion3D (Godot 4.8)

Inherits: `Node3D`

A traversable 3D region that `NavigationAgent3D`s can use for pathfinding.

## Properties

- `enabled: bool = true`: Determines if the `NavigationRegion3D` is enabled or disabled.
- `enter_cost: float = 0.0`: When pathfinding enters this region's navigation mesh from another region's navigation mesh, this property's value is added to the path distance used to determine the shortest path.
- `navigation_layers: int = 1`: A bitfield determining all navigation layers the region belongs to. These navigation layers can be checked upon when requesting a path with `NavigationServer3D.map_get_path`.
- `navigation_mesh: NavigationMesh`: The `NavigationMesh` resource to use.
- `travel_cost: float = 1.0`: When pathfinding moves inside this region's navigation mesh the traveled distances are multiplied with `travel_cost` for determining the shortest path.
- `use_edge_connections: bool = true` *(since 4.1)*: If enabled the navigation region will use edge connections to connect with other navigation regions within proximity of the navigation map edge connection margin.

## Methods

- `bake_navigation_mesh(on_thread: bool = true) -> void`: Bakes the `NavigationMesh`. If `on_thread` is set to `true` (default), the baking is done on a separate thread. Baking on separate thread is useful because navigation baking is not a cheap operation. When it is completed, it automatically sets the new `NavigationMesh`. Please note that baking on separate thread may be very slow if geometry is parsed from meshes as async access to each mesh involves heavy synchronization. Also, please note that baking on a separate thread is automatically disabled on operating systems that cannot use threads (such as Web with threads disabled).
- `get_bounds() -> AABB const` *(since 4.4)*: Returns the axis-aligned bounding box for the region's transformed navigation mesh.
- `get_navigation_layer_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `navigation_layers` bitmask is enabled, given a `layer_number` between 1 and 32.
- `get_navigation_map() -> RID const` *(since 4.2)*: Returns the current navigation map `RID` used by this region.
- `get_region_rid() -> RID const` **deprecated** Use `get_rid` instead.: Returns the `RID` of this region on the `NavigationServer3D`.
- `get_rid() -> RID const` *(since 4.2)*: Returns the `RID` of this region on the `NavigationServer3D`. Combined with `NavigationServer3D.map_get_closest_point_owner` can be used to identify the `NavigationRegion3D` closest to a point on the merged navigation map.
- `is_baking() -> bool const` *(since 4.3)*: Returns `true` when the `NavigationMesh` is being baked on a background thread.
- `set_navigation_layer_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `navigation_layers` bitmask, given a `layer_number` between 1 and 32.
- `set_navigation_map(navigation_map: RID) -> void` *(since 4.2)*: Sets the `RID` of the navigation map this region should use. By default the region will automatically join the `World3D` default navigation map so this function is only required to override the default map.

## Signals

- `bake_finished()`: Notifies when the navigation mesh bake operation is completed.
- `navigation_mesh_changed()`: Notifies when the `NavigationMesh` has changed.

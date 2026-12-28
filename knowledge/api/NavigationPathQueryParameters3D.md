# NavigationPathQueryParameters3D (Godot 4.8)

Inherits: `RefCounted`

Provides parameters for 3D navigation path queries.

## Properties

- `excluded_regions: RID[] = []` *(since 4.5)*: The list of region `RID`s that will be excluded from the path query. Use `NavigationRegion3D.get_rid` to get the `RID` associated with a `NavigationRegion3D` node.
- `included_regions: RID[] = []` *(since 4.5)*: The list of region `RID`s that will be included by the path query. Use `NavigationRegion3D.get_rid` to get the `RID` associated with a `NavigationRegion3D` node. If left empty all regions are included. If a region ends up being both included and excluded at the same time it will be excluded.
- `map: RID = RID()`: The navigation map `RID` used in the path query.
- `metadata_flags: int = 7`: Additional information to include with the navigation path.
- `navigation_layers: int = 1`: The navigation layers the query will use (as a bitmask).
- `path_postprocessing: int = 0`: The path postprocessing applied to the raw path corridor found by the `pathfinding_algorithm`.
- `path_return_max_length: float = 0.0` *(since 4.5)*: The maximum allowed length of the returned path in world units. A path will be clipped when going over this length. A value of `0` or below counts as disabled.
- `path_return_max_radius: float = 0.0` *(since 4.5)*: The maximum allowed radius in world units that the returned path can be from the path start. The path will be clipped when going over this radius. A value of `0` or below counts as disabled.
- `path_search_max_distance: float = 0.0` *(since 4.5)*: The maximum distance a searched polygon can be away from the start polygon before the pathfinding cancels the search for a path to the (possibly unreachable or very far away) target position polygon. In this case the pathfinding resets and builds a path from the start polygon to the polygon that was found closest to the target position so far. A value of `0` or below counts as unlimited. In case of unlimited the pathfinding will search all polygons connected with the start polygon until either the target position polygon is found or all available polygon search options are exhausted.
- `path_search_max_polygons: int = 4096` *(since 4.5)*: The maximum number of polygons that are searched before the pathfinding cancels the search for a path to the (possibly unreachable or very far away) target position polygon. In this case the pathfinding resets and builds a path from the start polygon to the polygon that was found closest to the target position so far. A value of `0` or below counts as unlimited. In case of unlimited the pathfinding will search all polygons connected with the start polygon until either the target position polygon is found or all available polygon search options are exhausted.
- `pathfinding_algorithm: int = 0`: The pathfinding algorithm used in the path query.
- `simplify_epsilon: float = 0.0` *(since 4.3)*: The path simplification amount in world units.
- `simplify_path: bool = false` *(since 4.3)*: If `true` a simplified version of the path will be returned with less critical path points removed. The simplification amount is controlled by `simplify_epsilon`. The simplification uses a variant of Ramer-Douglas-Peucker algorithm for curve point decimation.
- `start_position: Vector3 = Vector3(0, 0, 0)`: The pathfinding start position in global coordinates.
- `target_position: Vector3 = Vector3(0, 0, 0)`: The pathfinding target position in global coordinates.

## Constants

- `PATHFINDING_ALGORITHM_ASTAR = 0 [PathfindingAlgorithm]`: The path query uses the default A* pathfinding algorithm.
- `PATH_POSTPROCESSING_CORRIDORFUNNEL = 0 [PathPostProcessing]`: Applies a funnel algorithm to the raw path corridor found by the pathfinding algorithm. This will result in the shortest path possible inside the path corridor. This postprocessing very much depends on the navigation mesh polygon layout and the created corridor. Especially tile- or gridbased layouts can face artificial corners with diagonal movement due to a jagged path corridor imposed by the cell shapes.
- `PATH_POSTPROCESSING_EDGECENTERED = 1 [PathPostProcessing]`: Centers every position in the middle of the traveled navigation mesh's polygon edge. This creates better paths for tile- or grid-based layouts that restrict the movement to the cells' centers.
- `PATH_POSTPROCESSING_NONE = 2 [PathPostProcessing]` *(since 4.4)*: Applies no postprocessing and returns the raw path corridor as found by the pathfinding algorithm.
- `PATH_METADATA_INCLUDE_NONE = 0 [PathMetadataFlags]`: Don't include any additional metadata about the returned path.
- `PATH_METADATA_INCLUDE_TYPES = 1 [PathMetadataFlags]`: Include the type of navigation primitive (region or link) that each point of the path goes through.
- `PATH_METADATA_INCLUDE_RIDS = 2 [PathMetadataFlags]`: Include the `RID`s of the regions and links that each point of the path goes through.
- `PATH_METADATA_INCLUDE_OWNERS = 4 [PathMetadataFlags]`: Include the `ObjectID`s of the `Object`s which manage the regions and links each point of the path goes through.
- `PATH_METADATA_INCLUDE_ALL = 7 [PathMetadataFlags]`: Include all available metadata about the returned path.

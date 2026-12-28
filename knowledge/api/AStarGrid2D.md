# AStarGrid2D (Godot 4.8)

Inherits: `RefCounted`

An implementation of A* for finding the shortest path between two points on a partial 2D grid.

## Properties

- `cell_shape: int = 0` *(since 4.3)*: The cell shape. Affects how the positions are placed in the grid. If changed, `update` needs to be called before finding the next path.
- `cell_size: Vector2 = Vector2(1, 1)`: The size of the point cell which will be applied to calculate the resulting point position returned by `get_point_path`. If changed, `update` needs to be called before finding the next path.
- `default_compute_heuristic: int = 0`: The default `Heuristic` which will be used to calculate the cost between two points if `_compute_cost` was not overridden.
- `default_estimate_heuristic: int = 0`: The default `Heuristic` which will be used to calculate the cost between the point and the end point if `_estimate_cost` was not overridden.
- `diagonal_mode: int = 0`: A specific `DiagonalMode` mode which will force the path to avoid or accept the specified diagonals.
- `jumping_enabled: bool = false`: Enables or disables jumping to skip up the intermediate points and speeds up the searching algorithm.
- `offset: Vector2 = Vector2(0, 0)`: The offset of the grid which will be applied to calculate the resulting point position returned by `get_point_path`. If changed, `update` needs to be called before finding the next path.
- `region: Rect2i = Rect2i(0, 0, 0, 0)` *(since 4.1)*: The region of grid cells available for pathfinding. If changed, `update` needs to be called before finding the next path.
- `size: Vector2i = Vector2i(0, 0)` **deprecated** Use `region` instead.: The size of the grid (number of cells of size `cell_size` on each axis). If changed, `update` needs to be called before finding the next path.

## Methods

- `_compute_cost(from_id: Vector2i, to_id: Vector2i) -> float virtual const`: Called when computing the cost between two connected points.
- `_estimate_cost(from_id: Vector2i, end_id: Vector2i) -> float virtual const`: Called when estimating the cost between a point and the path's ending point.
- `clear() -> void`: Clears the grid and sets the `region` to `Rect2i(0, 0, 0, 0)`.
- `fill_solid_region(region: Rect2i, solid: bool = true) -> void` *(since 4.2)*: Fills the given `region` on the grid with the specified value for the solid flag.
- `fill_weight_scale_region(region: Rect2i, weight_scale: float) -> void` *(since 4.2)*: Fills the given `region` on the grid with the specified value for the weight scale.
- `get_id_path(from_id: Vector2i, to_id: Vector2i, allow_partial_path: bool = false) -> Vector2i[]`: Returns an array with the IDs of the points that form the path found by AStar2D between the given points. The array is ordered from the starting point to the ending point of the path.
- `get_point_data_in_region(region: Rect2i) -> Dictionary[] const` *(since 4.4)*: Returns an array of dictionaries with point data (`id`: `Vector2i`, `position`: `Vector2`, `solid`: `, `weight_scale`: [float]) within a `region`.
- `get_point_path(from_id: Vector2i, to_id: Vector2i, allow_partial_path: bool = false) -> PackedVector2Array`: Returns an array with the points that are in the path found by `AStarGrid2D` between the given points. The array is ordered from the starting point to the ending point of the path.
- `get_point_position(id: Vector2i) -> Vector2 const`: Returns the position of the point associated with the given `id`.
- `get_point_weight_scale(id: Vector2i) -> float const`: Returns the weight scale of the point associated with the given `id`.
- `is_dirty() -> bool const`: Indicates that the grid parameters were changed and `update` needs to be called.
- `is_in_bounds(x: int, y: int) -> bool const`: Returns `true` if the `x` and `y` is a valid grid coordinate (id), i.e. if it is inside `region`. Equivalent to `region.has_point(Vector2i(x, y))`.
- `is_in_boundsv(id: Vector2i) -> bool const`: Returns `true` if the `id` vector is a valid grid coordinate, i.e. if it is inside `region`. Equivalent to `region.has_point(id)`.
- `is_point_solid(id: Vector2i) -> bool const`: Returns `true` if a point is disabled for pathfinding. By default, all points are enabled.
- `set_point_solid(id: Vector2i, solid: bool = true) -> void`: Disables or enables the specified point for pathfinding. Useful for making an obstacle. By default, all points are enabled.
- `set_point_weight_scale(id: Vector2i, weight_scale: float) -> void`: Sets the `weight_scale` for the point with the given `id`. The `weight_scale` is multiplied by the result of `_compute_cost` when determining the overall cost of traveling across a segment from a neighboring point to this point.
- `update() -> void`: Updates the internal state of the grid according to the parameters to prepare it to search the path. Needs to be called if parameters like `region`, `cell_size` or `offset` are changed. `is_dirty` will return `true` if this is the case and this needs to be called.

## Constants

- `HEURISTIC_EUCLIDEAN = 0 [Heuristic]`: The `Euclidean heuristic` to be used for the pathfinding using the following formula:
- `HEURISTIC_MANHATTAN = 1 [Heuristic]`: The `Manhattan heuristic` to be used for the pathfinding using the following formula:
- `HEURISTIC_OCTILE = 2 [Heuristic]`: The Octile heuristic to be used for the pathfinding using the following formula:
- `HEURISTIC_CHEBYSHEV = 3 [Heuristic]`: The `Chebyshev heuristic` to be used for the pathfinding using the following formula:
- `HEURISTIC_MAX = 4 [Heuristic]`: Represents the size of the `Heuristic` enum.
- `DIAGONAL_MODE_ALWAYS = 0 [DiagonalMode]`: The pathfinding algorithm will ignore solid neighbors around the target cell and allow passing using diagonals.
- `DIAGONAL_MODE_NEVER = 1 [DiagonalMode]`: The pathfinding algorithm will ignore all diagonals and the way will be always orthogonal.
- `DIAGONAL_MODE_AT_LEAST_ONE_WALKABLE = 2 [DiagonalMode]`: The pathfinding algorithm will avoid using diagonals if at least two obstacles have been placed around the neighboring cells of the specific path segment.
- `DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES = 3 [DiagonalMode]`: The pathfinding algorithm will avoid using diagonals if any obstacle has been placed around the neighboring cells of the specific path segment.
- `DIAGONAL_MODE_MAX = 4 [DiagonalMode]`: Represents the size of the `DiagonalMode` enum.
- `CELL_SHAPE_SQUARE = 0 [CellShape]` *(since 4.3)*: Rectangular cell shape.
- `CELL_SHAPE_ISOMETRIC_RIGHT = 1 [CellShape]` *(since 4.3)*: Diamond cell shape (for isometric look). Cell coordinates layout where the horizontal axis goes up-right, and the vertical one goes down-right.
- `CELL_SHAPE_ISOMETRIC_DOWN = 2 [CellShape]` *(since 4.3)*: Diamond cell shape (for isometric look). Cell coordinates layout where the horizontal axis goes down-right, and the vertical one goes down-left.
- `CELL_SHAPE_MAX = 3 [CellShape]` *(since 4.3)*: Represents the size of the `CellShape` enum.

# TileMapLayer (Godot 4.8)

Inherits: `Node2D`
New in 4.3

Node for 2D tile-based maps.

## Properties

- `collision_enabled: bool = true`: Enable or disable collisions.
- `collision_visibility_mode: int = 0`: Show or hide the `TileMapLayer`'s collision shapes. If set to `DEBUG_VISIBILITY_MODE_DEFAULT`, this depends on the show collision debug settings.
- `enabled: bool = true`: If `false`, disables this `TileMapLayer` completely (rendering, collision, navigation, scene tiles, etc.)
- `navigation_enabled: bool = true`: If `true`, navigation regions are enabled.
- `navigation_visibility_mode: int = 0`: Show or hide the `TileMapLayer`'s navigation meshes. If set to `DEBUG_VISIBILITY_MODE_DEFAULT`, this depends on the show navigation debug settings.
- `occlusion_enabled: bool = true` *(since 4.4)*: Enable or disable light occlusion.
- `physics_quadrant_size: int = 16` *(since 4.5)*: The `TileMapLayer`'s physics quadrant size. Within a physics quadrant, cells with similar physics properties are grouped together and their collision shapes get merged. `physics_quadrant_size` defines the length of a square's side, in the map's coordinate system, that forms the quadrant. Thus, the default quadrant size groups together `16 * 16 = 256` tiles.
- `rendering_quadrant_size: int = 16`: The `TileMapLayer`'s rendering quadrant size. A quadrant is a group of tiles to be drawn together on a single canvas item, for optimization purposes. `rendering_quadrant_size` defines the length of a square's side, in the map's coordinate system, that forms the quadrant. Thus, the default quadrant size groups together `16 * 16 = 256` tiles.
- `tile_map_data: PackedByteArray = PackedByteArray()`: The raw tile map data as a byte array.
- `tile_set: TileSet`: The `TileSet` used by this layer. The textures, collisions, and additional behavior of all available tiles are stored here.
- `use_kinematic_bodies: bool = false`: If `true`, this `TileMapLayer` collision shapes will be instantiated as kinematic bodies. This can be needed for moving `TileMapLayer` nodes (i.e. moving platforms).
- `x_draw_order_reversed: bool = false`: If `CanvasItem.y_sort_enabled` is enabled, setting this to `true` will reverse the order the tiles are drawn on the X-axis.
- `y_sort_origin: int = 0`: This Y-sort origin value is added to each tile's Y-sort origin value. This allows, for example, to fake a different height level. This can be useful for top-down view games.

## Methods

- `_tile_data_runtime_update(coords: Vector2i, tile_data: TileData) -> void virtual`: Called with a `TileData` object about to be used internally by the `TileMapLayer`, allowing its modification at runtime.
- `_update_cells(coords: Vector2i[], forced_cleanup: bool) -> void virtual` *(since 4.4)*: Called when this `TileMapLayer`'s cells need an internal update. This update may be caused from individual cells being modified or by a change in the `tile_set` (causing all cells to be queued for an update). The first call to this function is always for initializing all the `TileMapLayer`'s cells. `coords` contains the coordinates of all modified cells, roughly in the order they were modified. `forced_cleanup` is `true` when the `TileMapLayer`'s internals should be fully cleaned up. This is the case when:
- `_use_tile_data_runtime_update(coords: Vector2i) -> bool virtual`: Should return `true` if the tile at coordinates `coords` requires a runtime update.
- `clear() -> void`: Clears all cells.
- `erase_cell(coords: Vector2i) -> void`: Erases the cell at coordinates `coords`.
- `fix_invalid_tiles() -> void`: Clears cells containing tiles that do not exist in the `tile_set`.
- `get_cell_alternative_tile(coords: Vector2i) -> int const`: Returns the tile alternative ID of the cell at coordinates `coords`.
- `get_cell_atlas_coords(coords: Vector2i) -> Vector2i const`: Returns the tile atlas coordinates ID of the cell at coordinates `coords`. Returns `Vector2i(-1, -1)` if the cell does not exist.
- `get_cell_source_id(coords: Vector2i) -> int const`: Returns the tile source ID of the cell at coordinates `coords`. Returns `-1` if the cell does not exist.
- `get_cell_tile_data(coords: Vector2i) -> TileData const`: Returns the `TileData` object associated with the given cell, or `null` if the cell does not exist or is not a `TileSetAtlasSource`.
- `get_coords_for_body_rid(body: RID) -> Vector2i const`: Returns the coordinates of the physics quadrant (see `physics_quadrant_size`) for given physics body `RID`. Such an `RID` can be retrieved from `KinematicCollision2D.get_collider_rid`, when colliding with a tile.
- `get_navigation_map() -> RID const`: Returns the `RID` of the `NavigationServer2D` navigation used by this `TileMapLayer`.
- `get_neighbor_cell(coords: Vector2i, neighbor: int) -> Vector2i const`: Returns the neighboring cell to the one at coordinates `coords`, identified by the `neighbor` direction. This method takes into account the different layouts a TileMap can take.
- `get_pattern(coords_array: Vector2i[]) -> TileMapPattern`: Creates and returns a new `TileMapPattern` from the given array of cells. See also `set_pattern`.
- `get_surrounding_cells(coords: Vector2i) -> Vector2i[]`: Returns the list of all neighboring cells to the one at `coords`. Any neighboring cell is one that is touching edges, so for a square cell 4 cells would be returned, for a hexagon 6 cells are returned.
- `get_used_cells() -> Vector2i[] const`: Returns a `Vector2i` array with the positions of all cells containing a tile. A cell is considered empty if its source identifier equals `-1`, its atlas coordinate identifier is `Vector2(-1, -1)` and its alternative identifier is `-1`.
- `get_used_cells_by_id(source_id: int = -1, atlas_coords: Vector2i = Vector2i(-1, -1), alternative_tile: int = -1) -> Vector2i[] const`: Returns a `Vector2i` array with the positions of all cells containing a tile. Tiles may be filtered according to their source (`source_id`), their atlas coordinates (`atlas_coords`), or alternative id (`alternative_tile`).
- `get_used_rect() -> Rect2i const`: Returns a rectangle enclosing the used (non-empty) tiles of the map.
- `has_body_rid(body: RID) -> bool const`: Returns whether the provided `body` `RID` belongs to one of this `TileMapLayer`'s cells.
- `is_cell_flipped_h(coords: Vector2i) -> bool const` *(since 4.4)*: Returns `true` if the cell at coordinates `coords` is flipped horizontally. The result is valid only for atlas sources.
- `is_cell_flipped_v(coords: Vector2i) -> bool const` *(since 4.4)*: Returns `true` if the cell at coordinates `coords` is flipped vertically. The result is valid only for atlas sources.
- `is_cell_transposed(coords: Vector2i) -> bool const` *(since 4.4)*: Returns `true` if the cell at coordinates `coords` is transposed. The result is valid only for atlas sources.
- `local_to_map(local_position: Vector2) -> Vector2i const`: Returns the map coordinates of the cell containing the given `local_position`. If `local_position` is in global coordinates, consider using `Node2D.to_local` before passing it to this method. See also `map_to_local`.
- `map_pattern(position_in_tilemap: Vector2i, coords_in_pattern: Vector2i, pattern: TileMapPattern) -> Vector2i`: Returns for the given coordinates `coords_in_pattern` in a `TileMapPattern` the corresponding cell coordinates if the pattern was pasted at the `position_in_tilemap` coordinates (see `set_pattern`). This mapping is required as in half-offset tile shapes, the mapping might not work by calculating `position_in_tile_map + coords_in_pattern`.
- `map_to_local(map_position: Vector2i) -> Vector2 const`: Returns the centered position of a cell in the `TileMapLayer`'s local coordinate space. To convert the returned value into global coordinates, use `Node2D.to_global`. See also `local_to_map`.
- `notify_runtime_tile_data_update() -> void`: Notifies the `TileMapLayer` node that calls to `_use_tile_data_runtime_update` or `_tile_data_runtime_update` will lead to different results. This will thus trigger a `TileMapLayer` update.
- `set_cell(coords: Vector2i, source_id: int = -1, atlas_coords: Vector2i = Vector2i(-1, -1), alternative_tile: int = 0) -> void`: Sets the tile identifiers for the cell at coordinates `coords`. Each tile of the `TileSet` is identified using three parts:
- `set_cells_terrain_connect(cells: Vector2i[], terrain_set: int, terrain: int, ignore_empty_terrains: bool = true) -> void`: Update all the cells in the `cells` coordinates array so that they use the given `terrain` for the given `terrain_set`. If an updated cell has the same terrain as one of its neighboring cells, this function tries to join the two. This function might update neighboring tiles if needed to create correct terrain transitions.
- `set_cells_terrain_path(path: Vector2i[], terrain_set: int, terrain: int, ignore_empty_terrains: bool = true) -> void`: Update all the cells in the `path` coordinates array so that they use the given `terrain` for the given `terrain_set`. The function will also connect two successive cell in the path with the same terrain. This function might update neighboring tiles if needed to create correct terrain transitions.
- `set_navigation_map(map: RID) -> void`: Sets a custom `map` as a `NavigationServer2D` navigation map. If not set, uses the default `World2D` navigation map instead.
- `set_pattern(position: Vector2i, pattern: TileMapPattern) -> void`: Pastes the `TileMapPattern` at the given `position` in the tile map. See also `get_pattern`.
- `update_internals() -> void`: Triggers a direct update of the `TileMapLayer`. Usually, calling this function is not needed, as `TileMapLayer` node updates automatically when one of its properties or cells is modified.

## Signals

- `changed()`: Emitted when this `TileMapLayer`'s properties changes, including changes to its assigned `TileSet`.

## Constants

- `DEBUG_VISIBILITY_MODE_DEFAULT = 0 [DebugVisibilityMode]`: Hide the collisions or navigation debug shapes in the editor, and use the debug settings to determine their visibility in game (i.e. `SceneTree.debug_collisions_hint` or `SceneTree.debug_navigation_hint`).
- `DEBUG_VISIBILITY_MODE_FORCE_HIDE = 2 [DebugVisibilityMode]`: Always hide the collisions or navigation debug shapes.
- `DEBUG_VISIBILITY_MODE_FORCE_SHOW = 1 [DebugVisibilityMode]`: Always show the collisions or navigation debug shapes.

# TileMap (Godot 4.8)

Inherits: `Node2D`
**Deprecated**: Use multiple `TileMapLayer` nodes instead. To convert a TileMap to a set of TileMapLayer nodes, open the TileMap bottom panel with the node selected, click the toolbox icon in the toolbar and choose 'Extract TileMap layers as individual TileMapLayer nodes'.

Node for 2D tile-based maps.

## Properties

- `collision_animatable: bool = false`: If enabled, the TileMap will see its collisions synced to the physics tick and change its collision type from static to kinematic. This is required to create TileMap-based moving platform.
- `collision_visibility_mode: int = 0`: Show or hide the TileMap's collision shapes. If set to `VISIBILITY_MODE_DEFAULT`, this depends on the show collision debug settings.
- `navigation_visibility_mode: int = 0`: Show or hide the TileMap's navigation meshes. If set to `VISIBILITY_MODE_DEFAULT`, this depends on the show navigation debug settings.
- `rendering_quadrant_size: int = 16` *(since 4.2)*: The TileMap's quadrant size. A quadrant is a group of tiles to be drawn together on a single canvas item, for optimization purposes. `rendering_quadrant_size` defines the length of a square's side, in the map's coordinate system, that forms the quadrant. Thus, the default quadrant size groups together `16 * 16 = 256` tiles.
- `tile_set: TileSet`: The `TileSet` used by this `TileMap`. The textures, collisions, and additional behavior of all available tiles are stored here.

## Methods

- `_tile_data_runtime_update(layer: int, coords: Vector2i, tile_data: TileData) -> void virtual`: Called with a TileData object about to be used internally by the TileMap, allowing its modification at runtime.
- `_use_tile_data_runtime_update(layer: int, coords: Vector2i) -> bool virtual`: Should return `true` if the tile at coordinates `coords` on layer `layer` requires a runtime update.
- `add_layer(to_position: int) -> void`: Adds a layer at the given position `to_position` in the array. If `to_position` is negative, the position is counted from the end, with `-1` adding the layer at the end of the array.
- `clear() -> void`: Clears all cells.
- `clear_layer(layer: int) -> void`: Clears all cells on the given layer.
- `erase_cell(layer: int, coords: Vector2i) -> void`: Erases the cell on layer `layer` at coordinates `coords`.
- `fix_invalid_tiles() -> void`: Clears cells that do not exist in the tileset.
- `force_update(layer: int = -1) -> void` **deprecated** Use `notify_runtime_tile_data_update` and/or `update_internals` instead.: Forces the TileMap and the layer `layer` to update.
- `get_cell_alternative_tile(layer: int, coords: Vector2i, use_proxies: bool = false) -> int const`: Returns the tile alternative ID of the cell on layer `layer` at `coords`.
- `get_cell_atlas_coords(layer: int, coords: Vector2i, use_proxies: bool = false) -> Vector2i const`: Returns the tile atlas coordinates ID of the cell on layer `layer` at coordinates `coords`. Returns `Vector2i(-1, -1)` if the cell does not exist.
- `get_cell_source_id(layer: int, coords: Vector2i, use_proxies: bool = false) -> int const`: Returns the tile source ID of the cell on layer `layer` at coordinates `coords`. Returns `-1` if the cell does not exist.
- `get_cell_tile_data(layer: int, coords: Vector2i, use_proxies: bool = false) -> TileData const`: Returns the `TileData` object associated with the given cell, or `null` if the cell does not exist or is not a `TileSetAtlasSource`.
- `get_coords_for_body_rid(body: RID) -> Vector2i`: Returns the coordinates of the tile for given physics body RID. Such RID can be retrieved from `KinematicCollision2D.get_collider_rid`, when colliding with a tile.
- `get_layer_for_body_rid(body: RID) -> int` *(since 4.1)*: Returns the tilemap layer of the tile for given physics body RID. Such RID can be retrieved from `KinematicCollision2D.get_collider_rid`, when colliding with a tile.
- `get_layer_modulate(layer: int) -> Color const`: Returns a TileMap layer's modulate.
- `get_layer_name(layer: int) -> String const`: Returns a TileMap layer's name.
- `get_layer_navigation_map(layer: int) -> RID const` *(since 4.2)*: Returns the `RID` of the `NavigationServer2D` navigation map assigned to the specified TileMap layer `layer`.
- `get_layer_y_sort_origin(layer: int) -> int const`: Returns a TileMap layer's Y sort origin.
- `get_layer_z_index(layer: int) -> int const`: Returns a TileMap layer's Z-index value.
- `get_layers_count() -> int const`: Returns the number of layers in the TileMap.
- `get_navigation_map(layer: int) -> RID const` **deprecated** Use `get_layer_navigation_map` instead.: Returns the `RID` of the `NavigationServer2D` navigation map assigned to the specified TileMap layer `layer`.
- `get_neighbor_cell(coords: Vector2i, neighbor: int) -> Vector2i const`: Returns the neighboring cell to the one at coordinates `coords`, identified by the `neighbor` direction. This method takes into account the different layouts a TileMap can take.
- `get_pattern(layer: int, coords_array: Vector2i[]) -> TileMapPattern`: Creates a new `TileMapPattern` from the given layer and set of cells.
- `get_surrounding_cells(coords: Vector2i) -> Vector2i[]`: Returns the list of all neighbourings cells to the one at `coords`.
- `get_used_cells(layer: int) -> Vector2i[] const`: Returns a `Vector2i` array with the positions of all cells containing a tile in the given layer. A cell is considered empty if its source identifier equals -1, its atlas coordinates identifiers is `Vector2(-1, -1)` and its alternative identifier is -1.
- `get_used_cells_by_id(layer: int, source_id: int = -1, atlas_coords: Vector2i = Vector2i(-1, -1), alternative_tile: int = -1) -> Vector2i[] const`: Returns a `Vector2i` array with the positions of all cells containing a tile in the given layer. Tiles may be filtered according to their source (`source_id`), their atlas coordinates (`atlas_coords`) or alternative id (`alternative_tile`).
- `get_used_rect() -> Rect2i const`: Returns a rectangle enclosing the used (non-empty) tiles of the map, including all layers.
- `is_cell_flipped_h(layer: int, coords: Vector2i, use_proxies: bool = false) -> bool const` *(since 4.4)*: Returns `true` if the cell on layer `layer` at coordinates `coords` is flipped horizontally. The result is valid only for atlas sources.
- `is_cell_flipped_v(layer: int, coords: Vector2i, use_proxies: bool = false) -> bool const` *(since 4.4)*: Returns `true` if the cell on layer `layer` at coordinates `coords` is flipped vertically. The result is valid only for atlas sources.
- `is_cell_transposed(layer: int, coords: Vector2i, use_proxies: bool = false) -> bool const` *(since 4.4)*: Returns `true` if the cell on layer `layer` at coordinates `coords` is transposed. The result is valid only for atlas sources.
- `is_layer_enabled(layer: int) -> bool const`: Returns if a layer is enabled.
- `is_layer_navigation_enabled(layer: int) -> bool const` *(since 4.2)*: Returns if a layer's built-in navigation regions generation is enabled.
- `is_layer_y_sort_enabled(layer: int) -> bool const`: Returns if a layer Y-sorts its tiles.
- `local_to_map(local_position: Vector2) -> Vector2i const`: Returns the map coordinates of the cell containing the given `local_position`. If `local_position` is in global coordinates, consider using `Node2D.to_local` before passing it to this method. See also `map_to_local`.
- `map_pattern(position_in_tilemap: Vector2i, coords_in_pattern: Vector2i, pattern: TileMapPattern) -> Vector2i`: Returns for the given coordinate `coords_in_pattern` in a `TileMapPattern` the corresponding cell coordinates if the pattern was pasted at the `position_in_tilemap` coordinates (see `set_pattern`). This mapping is required as in half-offset tile shapes, the mapping might not work by calculating `position_in_tile_map + coords_in_pattern`.
- `map_to_local(map_position: Vector2i) -> Vector2 const`: Returns the centered position of a cell in the TileMap's local coordinate space. To convert the returned value into global coordinates, use `Node2D.to_global`. See also `local_to_map`.
- `move_layer(layer: int, to_position: int) -> void`: Moves the layer at index `layer` to the given position `to_position` in the array.
- `notify_runtime_tile_data_update(layer: int = -1) -> void` *(since 4.2)*: Notifies the TileMap node that calls to `_use_tile_data_runtime_update` or `_tile_data_runtime_update` will lead to different results. This will thus trigger a TileMap update.
- `remove_layer(layer: int) -> void`: Removes the layer at index `layer`.
- `set_cell(layer: int, coords: Vector2i, source_id: int = -1, atlas_coords: Vector2i = Vector2i(-1, -1), alternative_tile: int = 0) -> void`: Sets the tile identifiers for the cell on layer `layer` at coordinates `coords`. Each tile of the `TileSet` is identified using three parts:
- `set_cells_terrain_connect(layer: int, cells: Vector2i[], terrain_set: int, terrain: int, ignore_empty_terrains: bool = true) -> void`: Update all the cells in the `cells` coordinates array so that they use the given `terrain` for the given `terrain_set`. If an updated cell has the same terrain as one of its neighboring cells, this function tries to join the two. This function might update neighboring tiles if needed to create correct terrain transitions.
- `set_cells_terrain_path(layer: int, path: Vector2i[], terrain_set: int, terrain: int, ignore_empty_terrains: bool = true) -> void`: Update all the cells in the `path` coordinates array so that they use the given `terrain` for the given `terrain_set`. The function will also connect two successive cell in the path with the same terrain. This function might update neighboring tiles if needed to create correct terrain transitions.
- `set_layer_enabled(layer: int, enabled: bool) -> void`: Enables or disables the layer `layer`. A disabled layer is not processed at all (no rendering, no physics, etc.).
- `set_layer_modulate(layer: int, modulate: Color) -> void`: Sets a layer's color. It will be multiplied by tile's color and TileMap's modulate.
- `set_layer_name(layer: int, name: String) -> void`: Sets a layer's name. This is mostly useful in the editor.
- `set_layer_navigation_enabled(layer: int, enabled: bool) -> void` *(since 4.2)*: Enables or disables a layer's built-in navigation regions generation. Disable this if you need to bake navigation regions from a TileMap using a `NavigationRegion2D` node.
- `set_layer_navigation_map(layer: int, map: RID) -> void` *(since 4.2)*: Assigns `map` as a `NavigationServer2D` navigation map for the specified TileMap layer `layer`.
- `set_layer_y_sort_enabled(layer: int, y_sort_enabled: bool) -> void`: Enables or disables a layer's Y-sorting. If a layer is Y-sorted, the layer will behave as a CanvasItem node where each of its tile gets Y-sorted.
- `set_layer_y_sort_origin(layer: int, y_sort_origin: int) -> void`: Sets a layer's Y-sort origin value. This Y-sort origin value is added to each tile's Y-sort origin value.
- `set_layer_z_index(layer: int, z_index: int) -> void`: Sets a layers Z-index value. This Z-index is added to each tile's Z-index value.
- `set_navigation_map(layer: int, map: RID) -> void` **deprecated** Use `set_layer_navigation_map` instead.: Assigns `map` as a `NavigationServer2D` navigation map for the specified TileMap layer `layer`.
- `set_pattern(layer: int, position: Vector2i, pattern: TileMapPattern) -> void`: Paste the given `TileMapPattern` at the given `position` and `layer` in the tile map.
- `update_internals() -> void` *(since 4.2)*: Triggers a direct update of the TileMap. Usually, calling this function is not needed, as TileMap node updates automatically when one of its properties or cells is modified.

## Signals

- `changed()`: Emitted when the `TileSet` of this TileMap changes.

## Constants

- `VISIBILITY_MODE_DEFAULT = 0 [VisibilityMode]`: Use the debug settings to determine visibility.
- `VISIBILITY_MODE_FORCE_HIDE = 2 [VisibilityMode]`: Always hide.
- `VISIBILITY_MODE_FORCE_SHOW = 1 [VisibilityMode]`: Always show.

## Removed (do NOT use, old AI training data may still suggest these)

- `cell_quadrant_size: int = 16` (last seen in 4.1)

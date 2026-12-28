# TileSetSource (Godot 4.8)

Inherits: `Resource`

Exposes a set of tiles for a `TileSet` resource.

## Methods

- `get_alternative_tile_id(atlas_coords: Vector2i, index: int) -> int const`: Returns the alternative ID for the tile with coordinates ID `atlas_coords` at index `index`.
- `get_alternative_tiles_count(atlas_coords: Vector2i) -> int const`: Returns the number of alternatives tiles for the coordinates ID `atlas_coords`.
- `get_tile_id(index: int) -> Vector2i const`: Returns the tile coordinates ID of the tile with index `index`.
- `get_tiles_count() -> int const`: Returns how many tiles this atlas source defines (not including alternative tiles).
- `has_alternative_tile(atlas_coords: Vector2i, alternative_tile: int) -> bool const`: Returns if the base tile at coordinates `atlas_coords` has an alternative with ID `alternative_tile`.
- `has_tile(atlas_coords: Vector2i) -> bool const`: Returns if this atlas has a tile with coordinates ID `atlas_coords`.

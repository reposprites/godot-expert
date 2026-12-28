# HeightMapShape3D (Godot 4.8)

Inherits: `Shape3D`

A 3D heightmap shape used for physics collision.

## Properties

- `map_data: PackedFloat32Array = PackedFloat32Array(0, 0, 0, 0)`: Heightmap data. The array's size must be equal to `map_width` multiplied by `map_depth`.
- `map_depth: int = 2`: Number of vertices in the depth of the heightmap. Changing this will resize the `map_data`.
- `map_width: int = 2`: Number of vertices in the width of the heightmap. Changing this will resize the `map_data`.

## Methods

- `get_max_height() -> float const` *(since 4.3)*: Returns the largest height value found in `map_data`. Recalculates only when `map_data` changes.
- `get_min_height() -> float const` *(since 4.3)*: Returns the smallest height value found in `map_data`. Recalculates only when `map_data` changes.
- `update_map_data_from_image(image: Image, height_min: float, height_max: float) -> void` *(since 4.3)*: Updates `map_data` with data read from an `Image` reference. Automatically resizes heightmap `map_width` and `map_depth` to fit the full image width and height.

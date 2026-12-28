# NavigationMeshSourceGeometryData2D (Godot 4.8)

Inherits: `Resource`
New in 4.2

Container for parsed source geometry data used in navigation mesh baking.

## Methods

- `add_obstruction_outline(shape_outline: PackedVector2Array) -> void`: Adds the outline points of a shape as obstructed area.
- `add_projected_obstruction(vertices: PackedVector2Array, carve: bool) -> void` *(since 4.3)*: Adds a projected obstruction shape to the source geometry. If `carve` is `true` the carved shape will not be affected by additional offsets (e.g. agent radius) of the navigation mesh baking process.
- `add_traversable_outline(shape_outline: PackedVector2Array) -> void`: Adds the outline points of a shape as traversable area.
- `append_obstruction_outlines(obstruction_outlines: PackedVector2Array[]) -> void` *(since 4.3)*: Appends another array of `obstruction_outlines` at the end of the existing obstruction outlines array.
- `append_traversable_outlines(traversable_outlines: PackedVector2Array[]) -> void` *(since 4.3)*: Appends another array of `traversable_outlines` at the end of the existing traversable outlines array.
- `clear() -> void`: Clears the internal data.
- `clear_projected_obstructions() -> void` *(since 4.3)*: Clears all projected obstructions.
- `get_bounds() -> Rect2` *(since 4.4)*: Returns an axis-aligned bounding box that covers all the stored geometry data. The bounds are calculated when calling this function with the result cached until further geometry changes are made.
- `get_obstruction_outlines() -> PackedVector2Array[] const`: Returns all the obstructed area outlines arrays.
- `get_projected_obstructions() -> Array const` *(since 4.3)*: Returns the projected obstructions as an `Array` of dictionaries. Each `Dictionary` contains the following entries:
- `get_traversable_outlines() -> PackedVector2Array[] const`: Returns all the traversable area outlines arrays.
- `has_data() -> bool`: Returns `true` when parsed source geometry data exists.
- `merge(other_geometry: NavigationMeshSourceGeometryData2D) -> void` *(since 4.3)*: Adds the geometry data of another `NavigationMeshSourceGeometryData2D` to the navigation mesh baking data.
- `set_obstruction_outlines(obstruction_outlines: PackedVector2Array[]) -> void`: Sets all the obstructed area outlines arrays.
- `set_projected_obstructions(projected_obstructions: Array) -> void` *(since 4.3)*: Sets the projected obstructions with an Array of Dictionaries with the following key value pairs:
- `set_traversable_outlines(traversable_outlines: PackedVector2Array[]) -> void`: Sets all the traversable area outlines arrays.

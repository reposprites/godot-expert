# OccluderPolygon2D (Godot 4.8)

Inherits: `Resource`

Defines a 2D polygon for LightOccluder2D.

## Properties

- `closed: bool = true`: If `true`, closes the polygon. A closed OccluderPolygon2D occludes the light coming from any direction. An opened OccluderPolygon2D occludes the light only at its outline's direction.
- `cull_mode: int = 0`: The culling mode to use.
- `polygon: PackedVector2Array = PackedVector2Array()`: A `Vector2` array with the index for polygon's vertices positions.

## Constants

- `CULL_DISABLED = 0 [CullMode]`: Culling is disabled. See `cull_mode`.
- `CULL_CLOCKWISE = 1 [CullMode]`: Culling is performed in the clockwise direction. See `cull_mode`.
- `CULL_COUNTER_CLOCKWISE = 2 [CullMode]`: Culling is performed in the counterclockwise direction. See `cull_mode`.

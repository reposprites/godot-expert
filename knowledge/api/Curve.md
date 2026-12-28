# Curve (Godot 4.8)

Inherits: `Resource`

A mathematical curve.

## Properties

- `bake_resolution: int = 100`: The number of points to include in the baked (i.e. cached) curve data.
- `max_domain: float = 1.0` *(since 4.4)*: The maximum domain (x-coordinate) that points can have.
- `max_value: float = 1.0`: The maximum value (y-coordinate) that points can have. Tangents can cause higher values between points.
- `min_domain: float = 0.0` *(since 4.4)*: The minimum domain (x-coordinate) that points can have.
- `min_value: float = 0.0`: The minimum value (y-coordinate) that points can have. Tangents can cause lower values between points.
- `point_count: int = 0`: The number of points describing the curve.
- `point_{index}/left_mode: int = 0` *(since 4.7)*: The left `TangentMode` for the point at `index`.
- `point_{index}/left_tangent: float = 0.0` *(since 4.7)*: The left tangent angle (in degrees) for the point at `index`.
- `point_{index}/position: Vector2 = Vector2(0, 0)` *(since 4.7)*: The position of the point at `index`.
- `point_{index}/right_mode: int = 0` *(since 4.7)*: The right `TangentMode` for the point at `index`.
- `point_{index}/right_tangent: float = 0.0` *(since 4.7)*: The right tangent angle (in degrees) for the point at `index`.

## Methods

- `add_point(position: Vector2, left_tangent: float = 0, right_tangent: float = 0, left_mode: int = 0, right_mode: int = 0) -> int`: Adds a point to the curve. For each side, if the `*_mode` is `TANGENT_LINEAR`, the `*_tangent` angle (in degrees) uses the slope of the curve halfway to the adjacent point. Allows custom assignments to the `*_tangent` angle if `*_mode` is set to `TANGENT_FREE`.
- `bake() -> void`: Recomputes the baked cache of points for the curve.
- `clean_dupes() -> void`: Removes duplicate points, i.e. points that are less than 0.00001 units (engine epsilon value) away from their neighbor on the curve.
- `clear_points() -> void`: Removes all points from the curve.
- `get_domain_range() -> float const` *(since 4.4)*: Returns the difference between `min_domain` and `max_domain`.
- `get_point_left_mode(index: int) -> int const`: Returns the left `TangentMode` for the point at `index`.
- `get_point_left_tangent(index: int) -> float const`: Returns the left tangent angle (in degrees) for the point at `index`.
- `get_point_position(index: int) -> Vector2 const`: Returns the curve coordinates for the point at `index`.
- `get_point_right_mode(index: int) -> int const`: Returns the right `TangentMode` for the point at `index`.
- `get_point_right_tangent(index: int) -> float const`: Returns the right tangent angle (in degrees) for the point at `index`.
- `get_value_range() -> float const` *(since 4.4)*: Returns the difference between `min_value` and `max_value`.
- `remove_point(index: int) -> void`: Removes the point at `index` from the curve.
- `sample(offset: float) -> float const`: Returns the Y value for the point that would exist at the X position `offset` along the curve.
- `sample_baked(offset: float) -> float const`: Returns the Y value for the point that would exist at the X position `offset` along the curve using the baked cache. Bakes the curve's points if not already baked.
- `set_point_left_mode(index: int, mode: int) -> void`: Sets the left `TangentMode` for the point at `index` to `mode`.
- `set_point_left_tangent(index: int, tangent: float) -> void`: Sets the left tangent angle for the point at `index` to `tangent`.
- `set_point_offset(index: int, offset: float) -> int`: Assigns the horizontal position `offset` to the point at `index`.
- `set_point_right_mode(index: int, mode: int) -> void`: Sets the right `TangentMode` for the point at `index` to `mode`.
- `set_point_right_tangent(index: int, tangent: float) -> void`: Sets the right tangent angle for the point at `index` to `tangent`.
- `set_point_value(index: int, y: float) -> void`: Assigns the vertical position `y` to the point at `index`.

## Signals

- `domain_changed()` *(since 4.4)*: Emitted when `max_domain` or `min_domain` is changed.
- `range_changed()`: Emitted when `max_value` or `min_value` is changed.

## Constants

- `TANGENT_FREE = 0 [TangentMode]`: The tangent on this side of the point is user-defined.
- `TANGENT_LINEAR = 1 [TangentMode]`: The curve calculates the tangent on this side of the point as the slope halfway towards the adjacent point.
- `TANGENT_MODE_COUNT = 2 [TangentMode]`: The total number of available tangent modes.

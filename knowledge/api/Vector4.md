# Vector4 (Godot 4.8)


A 4D vector using floating-point coordinates.

## Properties

- `w: float = 0.0`: The vector's W component. Also accessible by using the index position `[3]`.
- `x: float = 0.0`: The vector's X component. Also accessible by using the index position `[0]`.
- `y: float = 0.0`: The vector's Y component. Also accessible by using the index position `[1]`.
- `z: float = 0.0`: The vector's Z component. Also accessible by using the index position `[2]`.

## Methods

- `abs() -> Vector4 const`: Returns a new vector with all components in absolute values (i.e. positive).
- `ceil() -> Vector4 const`: Returns a new vector with all components rounded up (towards positive infinity).
- `clamp(min: Vector4, max: Vector4) -> Vector4 const`: Returns a new vector with all components clamped between the components of `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `clampf(min: float, max: float) -> Vector4 const` *(since 4.3)*: Returns a new vector with all components clamped between `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `cubic_interpolate(b: Vector4, pre_a: Vector4, post_b: Vector4, weight: float) -> Vector4 const`: Performs a cubic interpolation between this vector and `b` using `pre_a` and `post_b` as handles, and returns the result at position `weight`. `weight` is on the range of `0.0` to `1.0`, representing the amount of interpolation.
- `cubic_interpolate_in_time(b: Vector4, pre_a: Vector4, post_b: Vector4, weight: float, b_t: float, pre_a_t: float, post_b_t: float) -> Vector4 const`: Performs a cubic interpolation between this vector and `b` using `pre_a` and `post_b` as handles, and returns the result at position `weight`. `weight` is on the range of `0.0` to `1.0`, representing the amount of interpolation.
- `direction_to(to: Vector4) -> Vector4 const`: Returns the normalized vector pointing from this vector to `to`.
- `distance_squared_to(to: Vector4) -> float const`: Returns the squared `Euclidean distance` between this vector and `to`.
- `distance_to(to: Vector4) -> float const`: Returns the `Euclidean distance` between this vector and `to`.
- `dot(with: Vector4) -> float const`: Returns the dot product of this vector and `with`.
- `floor() -> Vector4 const`: Returns a new vector with all components rounded down (towards negative infinity).
- `inverse() -> Vector4 const`: Returns the inverse of the vector. This is the same as `Vector4(1.0 / v.x, 1.0 / v.y, 1.0 / v.z, 1.0 / v.w)`.
- `is_equal_approx(to: Vector4) -> bool const`: Returns `true` if this vector and `to` are approximately equal, by running `@GlobalScope.is_equal_approx` on each component.
- `is_finite() -> bool const`: Returns `true` if this vector is finite, by calling `@GlobalScope.is_finite` on each component.
- `is_normalized() -> bool const`: Returns `true` if the vector is normalized, i.e. its length is approximately equal to 1.
- `is_zero_approx() -> bool const`: Returns `true` if this vector's values are approximately zero, by running `@GlobalScope.is_zero_approx` on each component.
- `length() -> float const`: Returns the length (magnitude) of this vector.
- `length_squared() -> float const`: Returns the squared length (squared magnitude) of this vector.
- `lerp(to: Vector4, weight: float) -> Vector4 const`: Returns the result of the linear interpolation between this vector and `to` by amount `weight`. `weight` is on the range of `0.0` to `1.0`, representing the amount of interpolation.
- `max(with: Vector4) -> Vector4 const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector4(maxf(x, with.x), maxf(y, with.y), maxf(z, with.z), maxf(w, with.w))`.
- `max_axis_index() -> int const`: Returns the axis of the vector's highest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_X`.
- `maxf(with: float) -> Vector4 const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector4(maxf(x, with), maxf(y, with), maxf(z, with), maxf(w, with))`.
- `min(with: Vector4) -> Vector4 const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector4(minf(x, with.x), minf(y, with.y), minf(z, with.z), minf(w, with.w))`.
- `min_axis_index() -> int const`: Returns the axis of the vector's lowest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_W`.
- `minf(with: float) -> Vector4 const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector4(minf(x, with), minf(y, with), minf(z, with), minf(w, with))`.
- `normalized() -> Vector4 const`: Returns the result of scaling the vector to unit length. Equivalent to `v / v.length()`. Returns `(0, 0, 0, 0)` if `v.length() == 0`. See also `is_normalized`.
- `posmod(mod: float) -> Vector4 const`: Returns a vector composed of the `@GlobalScope.fposmod` of this vector's components and `mod`.
- `posmodv(modv: Vector4) -> Vector4 const`: Returns a vector composed of the `@GlobalScope.fposmod` of this vector's components and `modv`'s components.
- `round() -> Vector4 const`: Returns a new vector with all components rounded to the nearest integer, with halfway cases rounded away from zero.
- `sign() -> Vector4 const`: Returns a new vector with each component set to `1.0` if it's positive, `-1.0` if it's negative, and `0.0` if it's zero. The result is identical to calling `@GlobalScope.sign` on each component.
- `snapped(step: Vector4) -> Vector4 const`: Returns a new vector with each component snapped to the nearest multiple of the corresponding component in `step`. This can also be used to round the components to an arbitrary number of decimals.
- `snappedf(step: float) -> Vector4 const` *(since 4.3)*: Returns a new vector with each component snapped to the nearest multiple of `step`. This can also be used to round the components to an arbitrary number of decimals.

## Constants

- `AXIS_X = 0 [Axis]`: Enumerated value for the X axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_Y = 1 [Axis]`: Enumerated value for the Y axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_Z = 2 [Axis]`: Enumerated value for the Z axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_W = 3 [Axis]`: Enumerated value for the W axis. Returned by `max_axis_index` and `min_axis_index`.
- `ZERO = Vector4(0, 0, 0, 0)`: Zero vector, a vector with all components set to `0`.
- `ONE = Vector4(1, 1, 1, 1)`: One vector, a vector with all components set to `1`.
- `INF = Vector4(inf, inf, inf, inf)`: Infinity vector, a vector with all components set to `@GDScript.INF`.

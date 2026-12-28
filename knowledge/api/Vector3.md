# Vector3 (Godot 4.8)


A 3D vector using floating-point coordinates.

## Properties

- `x: float = 0.0`: The vector's X component. Also accessible by using the index position `[0]`.
- `y: float = 0.0`: The vector's Y component. Also accessible by using the index position `[1]`.
- `z: float = 0.0`: The vector's Z component. Also accessible by using the index position `[2]`.

## Methods

- `abs() -> Vector3 const`: Returns a new vector with all components in absolute values (i.e. positive).
- `angle_to(to: Vector3) -> float const`: Returns the unsigned minimum angle to the given vector, in radians.
- `bezier_derivative(control_1: Vector3, control_2: Vector3, end: Vector3, t: float) -> Vector3 const`: Returns the derivative at the given `t` on the `Bézier curve` defined by this vector and the given `control_1`, `control_2`, and `end` points.
- `bezier_interpolate(control_1: Vector3, control_2: Vector3, end: Vector3, t: float) -> Vector3 const`: Returns the point at the given `t` on the `Bézier curve` defined by this vector and the given `control_1`, `control_2`, and `end` points.
- `bounce(n: Vector3) -> Vector3 const`: Returns the vector "bounced off" from a plane defined by the given normal `n`.
- `ceil() -> Vector3 const`: Returns a new vector with all components rounded up (towards positive infinity).
- `clamp(min: Vector3, max: Vector3) -> Vector3 const`: Returns a new vector with all components clamped between the components of `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `clampf(min: float, max: float) -> Vector3 const` *(since 4.3)*: Returns a new vector with all components clamped between `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `cross(with: Vector3) -> Vector3 const`: Returns the cross product of this vector and `with`.
- `cubic_interpolate(b: Vector3, pre_a: Vector3, post_b: Vector3, weight: float) -> Vector3 const`: Performs a cubic interpolation between this vector and `b` using `pre_a` and `post_b` as handles, and returns the result at position `weight`. `weight` is on the range of `0.0` to `1.0`, representing the amount of interpolation.
- `cubic_interpolate_in_time(b: Vector3, pre_a: Vector3, post_b: Vector3, weight: float, b_t: float, pre_a_t: float, post_b_t: float) -> Vector3 const`: Performs a cubic interpolation between this vector and `b` using `pre_a` and `post_b` as handles, and returns the result at position `weight`. `weight` is on the range of `0.0` to `1.0`, representing the amount of interpolation.
- `direction_to(to: Vector3) -> Vector3 const`: Returns the normalized vector pointing from this vector to `to`.
- `distance_squared_to(to: Vector3) -> float const`: Returns the squared `Euclidean distance` between this vector and `to`.
- `distance_to(to: Vector3) -> float const`: Returns the `Euclidean distance` between this vector and `to`.
- `dot(with: Vector3) -> float const`: Returns the dot product of this vector and `with`. This can be used to compare the angle between two vectors. For example, this can be used to determine whether an enemy is facing the player.
- `floor() -> Vector3 const`: Returns a new vector with all components rounded down (towards negative infinity).
- `inverse() -> Vector3 const`: Returns the inverse of the vector. This is the same as `Vector3(1.0 / v.x, 1.0 / v.y, 1.0 / v.z)`.
- `is_equal_approx(to: Vector3) -> bool const`: Returns `true` if this vector and `to` are approximately equal, by running `@GlobalScope.is_equal_approx` on each component.
- `is_finite() -> bool const`: Returns `true` if this vector is finite, by calling `@GlobalScope.is_finite` on each component.
- `is_normalized() -> bool const`: Returns `true` if the vector is normalized, i.e. its length is approximately equal to 1.
- `is_zero_approx() -> bool const`: Returns `true` if this vector's values are approximately zero, by running `@GlobalScope.is_zero_approx` on each component.
- `length() -> float const`: Returns the length (magnitude) of this vector.
- `length_squared() -> float const`: Returns the squared length (squared magnitude) of this vector.
- `lerp(to: Vector3, weight: float) -> Vector3 const`: Returns the result of the linear interpolation between this vector and `to` by amount `weight`. `weight` is on the range of `0.0` to `1.0`, representing the amount of interpolation.
- `limit_length(length: float = 1.0) -> Vector3 const`: Returns the vector with a maximum length by limiting its length to `length`. If the vector is non-finite, the result is undefined.
- `max(with: Vector3) -> Vector3 const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector3(maxf(x, with.x), maxf(y, with.y), maxf(z, with.z))`.
- `max_axis_index() -> int const`: Returns the axis of the vector's highest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_X`.
- `maxf(with: float) -> Vector3 const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector3(maxf(x, with), maxf(y, with), maxf(z, with))`.
- `min(with: Vector3) -> Vector3 const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector3(minf(x, with.x), minf(y, with.y), minf(z, with.z))`.
- `min_axis_index() -> int const`: Returns the axis of the vector's lowest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_Z`.
- `minf(with: float) -> Vector3 const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector3(minf(x, with), minf(y, with), minf(z, with))`.
- `move_toward(to: Vector3, delta: float) -> Vector3 const`: Returns a new vector moved toward `to` by the fixed `delta` amount. Will not go past the final value.
- `normalized() -> Vector3 const`: Returns the result of scaling the vector to unit length. Equivalent to `v / v.length()`. Returns `(0, 0, 0)` if `v.length() == 0`. See also `is_normalized`.
- `octahedron_decode(uv: Vector2) -> Vector3 static`: Returns the `Vector3` from an octahedral-compressed form created using `octahedron_encode` (stored as a `Vector2`).
- `octahedron_encode() -> Vector2 const`: Returns the octahedral-encoded (oct32) form of this `Vector3` as a `Vector2`. Since a `Vector2` occupies 1/3 less memory compared to `Vector3`, this form of compression can be used to pass greater amounts of `normalized` `Vector3`s without increasing storage or memory requirements. See also `octahedron_decode`.
- `outer(with: Vector3) -> Basis const`: Returns the outer product with `with`.
- `posmod(mod: float) -> Vector3 const`: Returns a vector composed of the `@GlobalScope.fposmod` of this vector's components and `mod`.
- `posmodv(modv: Vector3) -> Vector3 const`: Returns a vector composed of the `@GlobalScope.fposmod` of this vector's components and `modv`'s components.
- `project(b: Vector3) -> Vector3 const`: Returns a new vector resulting from projecting this vector onto the given vector `b`. The resulting new vector is parallel to `b`. See also `slide`.
- `reflect(n: Vector3) -> Vector3 const`: Returns the result of reflecting the vector through a plane defined by the given normal vector `n`.
- `rotated(axis: Vector3, angle: float) -> Vector3 const`: Returns the result of rotating this vector around a given axis by `angle` (in radians). The axis must be a normalized vector. See also `@GlobalScope.deg_to_rad`.
- `round() -> Vector3 const`: Returns a new vector with all components rounded to the nearest integer, with halfway cases rounded away from zero.
- `sign() -> Vector3 const`: Returns a new vector with each component set to `1.0` if it's positive, `-1.0` if it's negative, and `0.0` if it's zero. The result is identical to calling `@GlobalScope.sign` on each component.
- `signed_angle_to(to: Vector3, axis: Vector3) -> float const`: Returns the signed angle to the given vector, in radians. The sign of the angle is positive in a counter-clockwise direction and negative in a clockwise direction when viewed from the side specified by the `axis`.
- `slerp(to: Vector3, weight: float) -> Vector3 const`: Returns the result of spherical linear interpolation between this vector and `to`, by amount `weight`. `weight` is on the range of 0.0 to 1.0, representing the amount of interpolation.
- `slide(n: Vector3) -> Vector3 const`: Returns a new vector resulting from sliding this vector along a plane with normal `n`. The resulting new vector is perpendicular to `n`, and is equivalent to this vector minus its projection on `n`. See also `project`.
- `snapped(step: Vector3) -> Vector3 const`: Returns a new vector with each component snapped to the nearest multiple of the corresponding component in `step`. This can also be used to round the components to an arbitrary number of decimals.
- `snappedf(step: float) -> Vector3 const` *(since 4.3)*: Returns a new vector with each component snapped to the nearest multiple of `step`. This can also be used to round the components to an arbitrary number of decimals.

## Constants

- `AXIS_X = 0 [Axis]`: Enumerated value for the X axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_Y = 1 [Axis]`: Enumerated value for the Y axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_Z = 2 [Axis]`: Enumerated value for the Z axis. Returned by `max_axis_index` and `min_axis_index`.
- `ZERO = Vector3(0, 0, 0)`: Zero vector, a vector with all components set to `0`.
- `ONE = Vector3(1, 1, 1)`: One vector, a vector with all components set to `1`.
- `INF = Vector3(inf, inf, inf)`: Infinity vector, a vector with all components set to `@GDScript.INF`.
- `LEFT = Vector3(-1, 0, 0)`: Left unit vector. Represents the local direction of left, and the global direction of west.
- `RIGHT = Vector3(1, 0, 0)`: Right unit vector. Represents the local direction of right, and the global direction of east.
- `UP = Vector3(0, 1, 0)`: Up unit vector.
- `DOWN = Vector3(0, -1, 0)`: Down unit vector.
- `FORWARD = Vector3(0, 0, -1)`: Forward unit vector. Represents the local direction of forward, and the global direction of north. Keep in mind that the forward direction for lights, cameras, etc is different from 3D assets like characters, which face towards the camera by convention. Use `Vector3.MODEL_FRONT` and similar constants when working in 3D asset space.
- `BACK = Vector3(0, 0, 1)`: Back unit vector. Represents the local direction of back, and the global direction of south.
- `MODEL_LEFT = Vector3(1, 0, 0)` *(since 4.1)*: Unit vector pointing towards the left side of imported 3D assets.
- `MODEL_RIGHT = Vector3(-1, 0, 0)` *(since 4.1)*: Unit vector pointing towards the right side of imported 3D assets.
- `MODEL_TOP = Vector3(0, 1, 0)` *(since 4.1)*: Unit vector pointing towards the top side (up) of imported 3D assets.
- `MODEL_BOTTOM = Vector3(0, -1, 0)` *(since 4.1)*: Unit vector pointing towards the bottom side (down) of imported 3D assets.
- `MODEL_FRONT = Vector3(0, 0, 1)` *(since 4.1)*: Unit vector pointing towards the front side (facing forward) of imported 3D assets.
- `MODEL_REAR = Vector3(0, 0, -1)` *(since 4.1)*: Unit vector pointing towards the rear side (back) of imported 3D assets.

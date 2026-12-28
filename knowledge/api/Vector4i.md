# Vector4i (Godot 4.8)


A 4D vector using integer coordinates.

## Properties

- `w: int = 0`: The vector's W component. Also accessible by using the index position `[3]`.
- `x: int = 0`: The vector's X component. Also accessible by using the index position `[0]`.
- `y: int = 0`: The vector's Y component. Also accessible by using the index position `[1]`.
- `z: int = 0`: The vector's Z component. Also accessible by using the index position `[2]`.

## Methods

- `abs() -> Vector4i const`: Returns a new vector with all components in absolute values (i.e. positive).
- `clamp(min: Vector4i, max: Vector4i) -> Vector4i const`: Returns a new vector with all components clamped between the components of `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `clampi(min: int, max: int) -> Vector4i const` *(since 4.3)*: Returns a new vector with all components clamped between `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `distance_squared_to(to: Vector4i) -> int const` *(since 4.3)*: Returns the squared `Euclidean distance` between this vector and `to`.
- `distance_to(to: Vector4i) -> float const` *(since 4.3)*: Returns the `Euclidean distance` between this vector and `to`.
- `length() -> float const`: Returns the length (magnitude) of this vector.
- `length_squared() -> int const`: Returns the squared length (squared magnitude) of this vector.
- `max(with: Vector4i) -> Vector4i const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector4i(maxi(x, with.x), maxi(y, with.y), maxi(z, with.z), maxi(w, with.w))`.
- `max_axis_index() -> int const`: Returns the axis of the vector's highest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_X`.
- `maxi(with: int) -> Vector4i const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector4i(maxi(x, with), maxi(y, with), maxi(z, with), maxi(w, with))`.
- `min(with: Vector4i) -> Vector4i const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector4i(mini(x, with.x), mini(y, with.y), mini(z, with.z), mini(w, with.w))`.
- `min_axis_index() -> int const`: Returns the axis of the vector's lowest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_W`.
- `mini(with: int) -> Vector4i const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector4i(mini(x, with), mini(y, with), mini(z, with), mini(w, with))`.
- `sign() -> Vector4i const`: Returns a new vector with each component set to `1` if it's positive, `-1` if it's negative, and `0` if it's zero. The result is identical to calling `@GlobalScope.sign` on each component.
- `snapped(step: Vector4i) -> Vector4i const`: Returns a new vector with each component snapped to the closest multiple of the corresponding component in `step`.
- `snappedi(step: int) -> Vector4i const` *(since 4.3)*: Returns a new vector with each component snapped to the closest multiple of `step`.

## Constants

- `AXIS_X = 0 [Axis]`: Enumerated value for the X axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_Y = 1 [Axis]`: Enumerated value for the Y axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_Z = 2 [Axis]`: Enumerated value for the Z axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_W = 3 [Axis]`: Enumerated value for the W axis. Returned by `max_axis_index` and `min_axis_index`.
- `ZERO = Vector4i(0, 0, 0, 0)`: Zero vector, a vector with all components set to `0`.
- `ONE = Vector4i(1, 1, 1, 1)`: One vector, a vector with all components set to `1`.
- `MIN = Vector4i(-2147483648, -2147483648, -2147483648, -2147483648)` *(since 4.2)*: Min vector, a vector with all components equal to `INT32_MIN`. Can be used as a negative integer equivalent of `Vector4.INF`.
- `MAX = Vector4i(2147483647, 2147483647, 2147483647, 2147483647)` *(since 4.2)*: Max vector, a vector with all components equal to `INT32_MAX`. Can be used as an integer equivalent of `Vector4.INF`.

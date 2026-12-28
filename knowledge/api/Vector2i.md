# Vector2i (Godot 4.8)


A 2D vector using integer coordinates.

## Properties

- `x: int = 0`: The vector's X component. Also accessible by using the index position `[0]`.
- `y: int = 0`: The vector's Y component. Also accessible by using the index position `[1]`.

## Methods

- `abs() -> Vector2i const`: Returns a new vector with all components in absolute values (i.e. positive).
- `aspect() -> float const`: Returns the aspect ratio of this vector, the ratio of `x` to `y`.
- `clamp(min: Vector2i, max: Vector2i) -> Vector2i const`: Returns a new vector with all components clamped between the components of `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `clampi(min: int, max: int) -> Vector2i const` *(since 4.3)*: Returns a new vector with all components clamped between `min` and `max`, by running `@GlobalScope.clamp` on each component.
- `distance_squared_to(to: Vector2i) -> int const` *(since 4.3)*: Returns the squared `Euclidean distance` between this vector and `to`.
- `distance_to(to: Vector2i) -> float const` *(since 4.3)*: Returns the `Euclidean distance` between this vector and `to`.
- `length() -> float const`: Returns the length (magnitude) of this vector.
- `length_squared() -> int const`: Returns the squared length (squared magnitude) of this vector.
- `max(with: Vector2i) -> Vector2i const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector2i(maxi(x, with.x), maxi(y, with.y))`.
- `max_axis_index() -> int const`: Returns the axis of the vector's highest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_X`.
- `maxi(with: int) -> Vector2i const` *(since 4.3)*: Returns the component-wise maximum of this and `with`, equivalent to `Vector2i(maxi(x, with), maxi(y, with))`.
- `min(with: Vector2i) -> Vector2i const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector2i(mini(x, with.x), mini(y, with.y))`.
- `min_axis_index() -> int const`: Returns the axis of the vector's lowest value. See `AXIS_*` constants. If all components are equal, this method returns `AXIS_Y`.
- `mini(with: int) -> Vector2i const` *(since 4.3)*: Returns the component-wise minimum of this and `with`, equivalent to `Vector2i(mini(x, with), mini(y, with))`.
- `sign() -> Vector2i const`: Returns a new vector with each component set to `1` if it's positive, `-1` if it's negative, and `0` if it's zero. The result is identical to calling `@GlobalScope.sign` on each component.
- `snapped(step: Vector2i) -> Vector2i const`: Returns a new vector with each component snapped to the closest multiple of the corresponding component in `step`.
- `snappedi(step: int) -> Vector2i const` *(since 4.3)*: Returns a new vector with each component snapped to the closest multiple of `step`.

## Constants

- `AXIS_X = 0 [Axis]`: Enumerated value for the X axis. Returned by `max_axis_index` and `min_axis_index`.
- `AXIS_Y = 1 [Axis]`: Enumerated value for the Y axis. Returned by `max_axis_index` and `min_axis_index`.
- `ZERO = Vector2i(0, 0)`: Zero vector, a vector with all components set to `0`.
- `ONE = Vector2i(1, 1)`: One vector, a vector with all components set to `1`.
- `MIN = Vector2i(-2147483648, -2147483648)` *(since 4.2)*: Min vector, a vector with all components equal to `INT32_MIN`. Can be used as a negative integer equivalent of `Vector2.INF`.
- `MAX = Vector2i(2147483647, 2147483647)` *(since 4.2)*: Max vector, a vector with all components equal to `INT32_MAX`. Can be used as an integer equivalent of `Vector2.INF`.
- `LEFT = Vector2i(-1, 0)`: Left unit vector. Represents the direction of left.
- `RIGHT = Vector2i(1, 0)`: Right unit vector. Represents the direction of right.
- `UP = Vector2i(0, -1)`: Up unit vector. Y is down in 2D, so this vector points -Y.
- `DOWN = Vector2i(0, 1)`: Down unit vector. Y is down in 2D, so this vector points +Y.

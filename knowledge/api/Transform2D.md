# Transform2D (Godot 4.8)


A 2×3 matrix representing a 2D transformation.

## Properties

- `origin: Vector2 = Vector2(0, 0)`: The translation offset of this transform, and the column `2` of the matrix. In 2D space, this can be seen as the position.
- `x: Vector2 = Vector2(1, 0)`: The transform basis's X axis, and the column `0` of the matrix. Combined with `y`, this represents the transform's rotation, scale, and skew.
- `y: Vector2 = Vector2(0, 1)`: The transform basis's Y axis, and the column `1` of the matrix. Combined with `x`, this represents the transform's rotation, scale, and skew.

## Methods

- `affine_inverse() -> Transform2D const`: Returns the inverted version of this transform. Unlike `inverse`, this method works with almost any basis, including non-uniform ones, but is slower.
- `basis_xform(v: Vector2) -> Vector2 const`: Returns a copy of the `v` vector, transformed (multiplied) by the transform basis's matrix. Unlike the multiplication operator (`*`), this method ignores the `origin`.
- `basis_xform_inv(v: Vector2) -> Vector2 const`: Returns a copy of the `v` vector, transformed (multiplied) by the inverse transform basis's matrix (see `inverse`). This method ignores the `origin`.
- `determinant() -> float const` *(since 4.1)*: Returns the `determinant` of this transform basis's matrix. For advanced math, this number can be used to determine a few attributes:
- `get_origin() -> Vector2 const`: Returns this transform's translation. Equivalent to `origin`.
- `get_rotation() -> float const`: Returns this transform's rotation (in radians). This is equivalent to `x`'s angle (see `Vector2.angle`).
- `get_scale() -> Vector2 const`: Returns the length of both `x` and `y`, as a `Vector2`. If this transform's basis is not skewed, this value is the scaling factor. It is not affected by rotation.
- `get_skew() -> float const`: Returns this transform's skew (in radians).
- `interpolate_with(xform: Transform2D, weight: float) -> Transform2D const`: Returns the result of the linear interpolation between this transform and `xform` by the given `weight`.
- `inverse() -> Transform2D const`: Returns the `inverted version of this transform`.
- `is_conformal() -> bool const` *(since 4.2)*: Returns `true` if this transform's basis is conformal. A conformal basis is both `orthogonal` (the axes are perpendicular to each other) and `uniform` (the axes share the same length). This method can be especially useful during physics calculations.
- `is_equal_approx(xform: Transform2D) -> bool const`: Returns `true` if this transform and `xform` are approximately equal, by running `@GlobalScope.is_equal_approx` on each component.
- `is_finite() -> bool const`: Returns `true` if this transform is finite, by calling `@GlobalScope.is_finite` on each component.
- `looking_at(target: Vector2 = Vector2(0, 0)) -> Transform2D const`: Returns a copy of the transform rotated such that the rotated X-axis points towards the `target` position, in global space.
- `orthonormalized() -> Transform2D const`: Returns a copy of this transform with its basis orthonormalized. An orthonormal basis is both `orthogonal` (the axes are perpendicular to each other) and `normalized` (the axes have a length of `1.0`), which also means it can only represent a rotation.
- `rotated(angle: float) -> Transform2D const`: Returns a copy of this transform rotated by the given `angle` (in radians).
- `rotated_local(angle: float) -> Transform2D const`: Returns a copy of the transform rotated by the given `angle` (in radians).
- `scaled(scale: Vector2) -> Transform2D const`: Returns a copy of the transform scaled by the given `scale` factor.
- `scaled_local(scale: Vector2) -> Transform2D const`: Returns a copy of the transform scaled by the given `scale` factor.
- `translated(offset: Vector2) -> Transform2D const`: Returns a copy of the transform translated by the given `offset`.
- `translated_local(offset: Vector2) -> Transform2D const`: Returns a copy of the transform translated by the given `offset`.

## Constants

- `IDENTITY = Transform2D(1, 0, 0, 1, 0, 0)`: The identity `Transform2D`. This is a transform with no translation, no rotation, and a scale of `Vector2.ONE`. This also means that:
- `FLIP_X = Transform2D(-1, 0, 0, 1, 0, 0)`: When any transform is multiplied by `FLIP_X`, it negates all components of the `x` axis (the X column).
- `FLIP_Y = Transform2D(1, 0, 0, -1, 0, 0)`: When any transform is multiplied by `FLIP_Y`, it negates all components of the `y` axis (the Y column).

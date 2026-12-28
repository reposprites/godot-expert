# Transform3D (Godot 4.8)


A 3×4 matrix representing a 3D transformation.

## Properties

- `basis: Basis = Basis(1, 0, 0, 0, 1, 0, 0, 0, 1)`: The `Basis` of this transform. It is composed by 3 axes (`Basis.x`, `Basis.y`, and `Basis.z`). Together, these represent the transform's rotation, scale, and shear.
- `origin: Vector3 = Vector3(0, 0, 0)`: The translation offset of this transform. In 3D space, this can be seen as the position.

## Methods

- `affine_inverse() -> Transform3D const`: Returns the inverted version of this transform. Unlike `inverse`, this method works with almost any `basis`, including non-uniform ones, but is slower. See also `Basis.inverse`.
- `interpolate_with(xform: Transform3D, weight: float) -> Transform3D const`: Returns the result of the linear interpolation between this transform and `xform` by the given `weight`.
- `inverse() -> Transform3D const`: Returns the `inverted version of this transform`. See also `Basis.inverse`.
- `is_equal_approx(xform: Transform3D) -> bool const`: Returns `true` if this transform and `xform` are approximately equal, by running `@GlobalScope.is_equal_approx` on each component.
- `is_finite() -> bool const`: Returns `true` if this transform is finite, by calling `@GlobalScope.is_finite` on each component.
- `looking_at(target: Vector3, up: Vector3 = Vector3(0, 1, 0), use_model_front: bool = false) -> Transform3D const`: Returns a copy of this transform rotated so that the forward axis (-Z) points towards the `target` position.
- `orthonormalized() -> Transform3D const`: Returns a copy of this transform with its `basis` orthonormalized. An orthonormal basis is both `orthogonal` (the axes are perpendicular to each other) and `normalized` (the axes have a length of `1.0`), which also means it can only represent a rotation. See also `Basis.orthonormalized`.
- `rotated(axis: Vector3, angle: float) -> Transform3D const`: Returns a copy of this transform rotated around the given `axis` by the given `angle` (in radians).
- `rotated_local(axis: Vector3, angle: float) -> Transform3D const`: Returns a copy of this transform rotated around the given `axis` by the given `angle` (in radians).
- `scaled(scale: Vector3) -> Transform3D const`: Returns a copy of this transform scaled by the given `scale` factor.
- `scaled_local(scale: Vector3) -> Transform3D const`: Returns a copy of this transform scaled by the given `scale` factor.
- `translated(offset: Vector3) -> Transform3D const`: Returns a copy of this transform translated by the given `offset`.
- `translated_local(offset: Vector3) -> Transform3D const`: Returns a copy of this transform translated by the given `offset`.

## Constants

- `IDENTITY = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: The identity `Transform3D`. This is a transform with no translation, no rotation, and a scale of `Vector3.ONE`. Its `basis` is equal to `Basis.IDENTITY`. This also means that:
- `FLIP_X = Transform3D(-1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: `Transform3D` with mirroring applied perpendicular to the YZ plane. Its `basis` is equal to `Basis.FLIP_X`.
- `FLIP_Y = Transform3D(1, 0, 0, 0, -1, 0, 0, 0, 1, 0, 0, 0)`: `Transform3D` with mirroring applied perpendicular to the XZ plane. Its `basis` is equal to `Basis.FLIP_Y`.
- `FLIP_Z = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, -1, 0, 0, 0)`: `Transform3D` with mirroring applied perpendicular to the XY plane. Its `basis` is equal to `Basis.FLIP_Z`.

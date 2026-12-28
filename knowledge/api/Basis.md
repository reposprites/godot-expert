# Basis (Godot 4.8)


A 3×3 matrix for representing 3D rotation and scale.

## Properties

- `x: Vector3 = Vector3(1, 0, 0)`: The basis's X axis, and the column `0` of the matrix.
- `y: Vector3 = Vector3(0, 1, 0)`: The basis's Y axis, and the column `1` of the matrix.
- `z: Vector3 = Vector3(0, 0, 1)`: The basis's Z axis, and the column `2` of the matrix.

## Methods

- `determinant() -> float const`: Returns the `determinant` of this basis's matrix. For advanced math, this number can be used to determine a few attributes:
- `from_euler(euler: Vector3, order: int = 2) -> Basis static`: Constructs a new `Basis` that only represents rotation from the given `Vector3` of `Euler angles`, in radians.
- `from_scale(scale: Vector3) -> Basis static`: Constructs a new `Basis` that only represents scale, with no rotation or shear, from the given `scale` vector.
- `get_euler(order: int = 2) -> Vector3 const`: Returns this basis's rotation as a `Vector3` of `Euler angles`, in radians. For the returned value:
- `get_rotation_quaternion() -> Quaternion const`: Returns this basis's rotation as a `Quaternion`.
- `get_scale() -> Vector3 const`: Returns the length of each axis of this basis, as a `Vector3`. If the basis is not sheared, this value is the scaling factor. It is not affected by rotation.
- `inverse() -> Basis const`: Returns the `inverse of this basis's matrix`.
- `is_conformal() -> bool const` *(since 4.2)*: Returns `true` if this basis is conformal. A conformal basis is both `orthogonal` (the axes are perpendicular to each other) and `uniform` (the axes share the same length). This method can be especially useful during physics calculations.
- `is_equal_approx(b: Basis) -> bool const`: Returns `true` if this basis and `b` are approximately equal, by calling `@GlobalScope.is_equal_approx` on all vector components.
- `is_finite() -> bool const`: Returns `true` if this basis is finite, by calling `@GlobalScope.is_finite` on all vector components.
- `is_orthonormal() -> bool const` *(since 4.7)*: Returns `true` if this basis is orthonormal. An orthonormal basis is both `orthogonal` (the axes are perpendicular to each other) and `normalized` (the length of every axis is `1.0`). This method can be especially useful during physics calculations.
- `looking_at(target: Vector3, up: Vector3 = Vector3(0, 1, 0), use_model_front: bool = false) -> Basis static`: Creates a new `Basis` with a rotation such that the forward axis (-Z) points towards the `target` position.
- `orthonormalized() -> Basis const`: Returns the orthonormalized version of this basis. An orthonormal basis is both `orthogonal` (the axes are perpendicular to each other) and `normalized` (the axes have a length of `1.0`), which also means it can only represent a rotation.
- `rotated(axis: Vector3, angle: float) -> Basis const`: Returns a copy of this basis rotated around the given `axis` by the given `angle` (in radians).
- `scaled(scale: Vector3) -> Basis const`: Returns this basis with each axis's components scaled by the given `scale`'s components.
- `scaled_local(scale: Vector3) -> Basis const` *(since 4.5)*: Returns this basis with each axis scaled by the corresponding component in the given `scale`.
- `slerp(to: Basis, weight: float) -> Basis const`: Performs a spherical-linear interpolation with the `to` basis, given a `weight`. Both this basis and `to` should represent a rotation.
- `tdotx(with: Vector3) -> float const`: Returns the transposed dot product between `with` and the `x` axis (see `transposed`).
- `tdoty(with: Vector3) -> float const`: Returns the transposed dot product between `with` and the `y` axis (see `transposed`).
- `tdotz(with: Vector3) -> float const`: Returns the transposed dot product between `with` and the `z` axis (see `transposed`).
- `transposed() -> Basis const`: Returns the transposed version of this basis. This turns the basis matrix's columns into rows, and its rows into columns.

## Constants

- `IDENTITY = Basis(1, 0, 0, 0, 1, 0, 0, 0, 1)`: The identity `Basis`. This is an orthonormal basis with no rotation, no shear, and a scale of `Vector3.ONE`. This also means that:
- `FLIP_X = Basis(-1, 0, 0, 0, 1, 0, 0, 0, 1)`: When any basis is multiplied by `FLIP_X`, it negates all components of the `x` axis (the X column).
- `FLIP_Y = Basis(1, 0, 0, 0, -1, 0, 0, 0, 1)`: When any basis is multiplied by `FLIP_Y`, it negates all components of the `y` axis (the Y column).
- `FLIP_Z = Basis(1, 0, 0, 0, 1, 0, 0, 0, -1)`: When any basis is multiplied by `FLIP_Z`, it negates all components of the `z` axis (the Z column).

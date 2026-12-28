# Plane (Godot 4.8)


A plane in Hessian normal form.

## Properties

- `d: float = 0.0`: The distance from the origin to the plane, expressed in terms of `normal` (according to its direction and magnitude). Actual absolute distance from the origin to the plane can be calculated as `abs(d) / normal.length()` (if `normal` has zero length then this `Plane` does not represent a valid plane).
- `normal: Vector3 = Vector3(0, 0, 0)`: The normal of the plane, typically a unit vector. Shouldn't be a zero vector as `Plane` with such `normal` does not represent a valid plane.
- `x: float = 0.0`: The X component of the plane's `normal` vector.
- `y: float = 0.0`: The Y component of the plane's `normal` vector.
- `z: float = 0.0`: The Z component of the plane's `normal` vector.

## Methods

- `distance_to(point: Vector3) -> float const`: Returns the shortest distance from the plane to the position `point`. If the point is above the plane, the distance will be positive. If below, the distance will be negative.
- `get_center() -> Vector3 const`: Returns the center of the plane.
- `has_point(point: Vector3, tolerance: float = 1e-05) -> bool const`: Returns `true` if `point` is inside the plane. Comparison uses a custom minimum `tolerance` threshold.
- `intersect_3(b: Plane, c: Plane) -> Variant const`: Returns the intersection point of the three planes `b`, `c` and this plane. If no intersection is found, `null` is returned.
- `intersects_ray(from: Vector3, dir: Vector3) -> Variant const`: Returns the intersection point of a ray consisting of the position `from` and the direction normal `dir` with this plane. If no intersection is found, `null` is returned.
- `intersects_segment(from: Vector3, to: Vector3) -> Variant const`: Returns the intersection point of a segment from position `from` to position `to` with this plane. If no intersection is found, `null` is returned.
- `is_equal_approx(to_plane: Plane) -> bool const`: Returns `true` if this plane and `to_plane` are approximately equal, by running `@GlobalScope.is_equal_approx` on each component.
- `is_finite() -> bool const`: Returns `true` if this plane is finite, by calling `@GlobalScope.is_finite` on each component.
- `is_point_over(point: Vector3) -> bool const`: Returns `true` if `point` is located above the plane.
- `normalized() -> Plane const`: Returns a copy of the plane, with normalized `normal` (so it's a unit vector). Returns `Plane(0, 0, 0, 0)` if `normal` can't be normalized (it has zero length).
- `project(point: Vector3) -> Vector3 const`: Returns the orthogonal projection of `point` into a point in the plane.

## Constants

- `PLANE_YZ = Plane(1, 0, 0, 0)`: A plane that extends in the Y and Z axes (normal vector points +X).
- `PLANE_XZ = Plane(0, 1, 0, 0)`: A plane that extends in the X and Z axes (normal vector points +Y).
- `PLANE_XY = Plane(0, 0, 1, 0)`: A plane that extends in the X and Y axes (normal vector points +Z).

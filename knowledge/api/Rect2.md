# Rect2 (Godot 4.8)


A 2D axis-aligned bounding box using floating-point coordinates.

## Properties

- `end: Vector2 = Vector2(0, 0)`: The ending point. This is usually the bottom-right corner of the rectangle, and is equivalent to `position + size`. Setting this point affects the `size`.
- `position: Vector2 = Vector2(0, 0)`: The origin point. This is usually the top-left corner of the rectangle.
- `size: Vector2 = Vector2(0, 0)`: The rectangle's width and height, starting from `position`. Setting this value also affects the `end` point.

## Methods

- `abs() -> Rect2 const`: Returns a `Rect2` equivalent to this rectangle, with its width and height modified to be non-negative values, and with its `position` being the top-left corner of the rectangle.
- `encloses(b: Rect2) -> bool const`: Returns `true` if this rectangle `completely` encloses the `b` rectangle.
- `expand(to: Vector2) -> Rect2 const`: Returns a copy of this rectangle expanded to align the edges with the given `to` point, if necessary.
- `get_area() -> float const`: Returns the rectangle's area. This is equivalent to `size.x * size.y`. See also `has_area`.
- `get_center() -> Vector2 const`: Returns the center point of the rectangle. This is the same as `position + (size / 2.0)`.
- `get_support(direction: Vector2) -> Vector2 const` *(since 4.4)*: Returns the vertex's position of this rect that's the farthest in the given direction. This point is commonly known as the support point in collision detection algorithms.
- `grow(amount: float) -> Rect2 const`: Returns a copy of this rectangle extended on all sides by the given `amount`. A negative `amount` shrinks the rectangle instead. See also `grow_individual` and `grow_side`.
- `grow_individual(left: float, top: float, right: float, bottom: float) -> Rect2 const`: Returns a copy of this rectangle with its `left`, `top`, `right`, and `bottom` sides extended by the given amounts. Negative values shrink the sides, instead. See also `grow` and `grow_side`.
- `grow_side(side: int, amount: float) -> Rect2 const`: Returns a copy of this rectangle with its `side` extended by the given `amount` (see `Side` constants). A negative `amount` shrinks the rectangle, instead. See also `grow` and `grow_individual`.
- `has_area() -> bool const`: Returns `true` if this rectangle has positive width and height. See also `get_area`.
- `has_point(point: Vector2) -> bool const`: Returns `true` if the rectangle contains the given `point`. By convention, points on the right and bottom edges are `not` included.
- `intersection(b: Rect2) -> Rect2 const`: Returns the intersection between this rectangle and `b`. If the rectangles do not intersect, returns an empty `Rect2`.
- `intersects(b: Rect2, include_borders: bool = false) -> bool const`: Returns `true` if this rectangle overlaps with the `b` rectangle. The edges of both rectangles are excluded, unless `include_borders` is `true`.
- `is_equal_approx(rect: Rect2) -> bool const`: Returns `true` if this rectangle and `rect` are approximately equal, by calling `Vector2.is_equal_approx` on the `position` and the `size`.
- `is_finite() -> bool const`: Returns `true` if this rectangle's values are finite, by calling `Vector2.is_finite` on the `position` and the `size`.
- `merge(b: Rect2) -> Rect2 const`: Returns a `Rect2` that encloses both this rectangle and `b` around the edges. See also `encloses`.

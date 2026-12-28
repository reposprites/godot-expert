# Rect2i (Godot 4.8)


A 2D axis-aligned bounding box using integer coordinates.

## Properties

- `end: Vector2i = Vector2i(0, 0)`: The ending point. This is usually the bottom-right corner of the rectangle, and is equivalent to `position + size`. Setting this point affects the `size`.
- `position: Vector2i = Vector2i(0, 0)`: The origin point. This is usually the top-left corner of the rectangle.
- `size: Vector2i = Vector2i(0, 0)`: The rectangle's width and height, starting from `position`. Setting this value also affects the `end` point.

## Methods

- `abs() -> Rect2i const`: Returns a `Rect2i` equivalent to this rectangle, with its width and height modified to be non-negative values, and with its `position` being the top-left corner of the rectangle.
- `encloses(b: Rect2i) -> bool const`: Returns `true` if this `Rect2i` completely encloses another one.
- `expand(to: Vector2i) -> Rect2i const`: Returns a copy of this rectangle expanded to align the edges with the given `to` point, if necessary.
- `get_area() -> int const`: Returns the rectangle's area. This is equivalent to `size.x * size.y`. See also `has_area`.
- `get_center() -> Vector2i const`: Returns the center point of the rectangle. This is the same as `position + (size / 2)`.
- `grow(amount: int) -> Rect2i const`: Returns a copy of this rectangle extended on all sides by the given `amount`. A negative `amount` shrinks the rectangle instead. See also `grow_individual` and `grow_side`.
- `grow_individual(left: int, top: int, right: int, bottom: int) -> Rect2i const`: Returns a copy of this rectangle with its `left`, `top`, `right`, and `bottom` sides extended by the given amounts. Negative values shrink the sides, instead. See also `grow` and `grow_side`.
- `grow_side(side: int, amount: int) -> Rect2i const`: Returns a copy of this rectangle with its `side` extended by the given `amount` (see `Side` constants). A negative `amount` shrinks the rectangle, instead. See also `grow` and `grow_individual`.
- `has_area() -> bool const`: Returns `true` if this rectangle has positive width and height. See also `get_area`.
- `has_point(point: Vector2i) -> bool const`: Returns `true` if the rectangle contains the given `point`. By convention, points on the right and bottom edges are `not` included.
- `intersection(b: Rect2i) -> Rect2i const`: Returns the intersection between this rectangle and `b`. If the rectangles do not intersect, returns an empty `Rect2i`.
- `intersects(b: Rect2i) -> bool const`: Returns `true` if this rectangle overlaps with the `b` rectangle. The edges of both rectangles are excluded.
- `merge(b: Rect2i) -> Rect2i const`: Returns a `Rect2i` that encloses both this rectangle and `b` around the edges. See also `encloses`.

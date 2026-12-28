# Line2D (Godot 4.8)

Inherits: `Node2D`

A 2D polyline that can optionally be textured.

## Properties

- `antialiased: bool = false`: If `true`, the polyline's border will be anti-aliased.
- `begin_cap_mode: int = 0`: The style of the beginning of the polyline, if `closed` is `false`.
- `closed: bool = false` *(since 4.2)*: If `true` and the polyline has more than 2 points, the last point and the first one will be connected by a segment.
- `default_color: Color = Color(1, 1, 1, 1)`: The color of the polyline. Will not be used if a gradient is set.
- `end_cap_mode: int = 0`: The style of the end of the polyline, if `closed` is `false`.
- `gradient: Gradient`: The gradient is drawn through the whole line from start to finish. The `default_color` will not be used if this property is set.
- `joint_mode: int = 0`: The style of the connections between segments of the polyline.
- `points: PackedVector2Array = PackedVector2Array()`: The points of the polyline, interpreted in local 2D coordinates. Segments are drawn between the adjacent points in this array.
- `round_precision: int = 8`: The smoothness used for rounded joints and caps. Higher values result in smoother corners, but are more demanding to render and update.
- `sharp_limit: float = 2.0`: Determines the miter limit of the polyline. Normally, when `joint_mode` is set to `LINE_JOINT_SHARP`, sharp angles fall back to using the logic of `LINE_JOINT_BEVEL` joints to prevent very long miters. Higher values of this property mean that the fallback to a bevel joint will happen at sharper angles.
- `texture: Texture2D`: The texture used for the polyline. Uses `texture_mode` for drawing style.
- `texture_mode: int = 0`: The style to render the `texture` of the polyline.
- `width: float = 10.0`: The polyline's width.
- `width_curve: Curve`: The polyline's width curve. The width of the polyline over its length will be equivalent to the value of the width curve over its domain. The width curve should be a unit `Curve`.

## Methods

- `add_point(position: Vector2, index: int = -1) -> void`: Adds a point with the specified `position` relative to the polyline's own position. If no `index` is provided, the new point will be added to the end of the points array.
- `clear_points() -> void`: Removes all points from the polyline, making it empty.
- `get_point_count() -> int const`: Returns the number of points in the polyline.
- `get_point_position(index: int) -> Vector2 const`: Returns the position of the point at index `index`.
- `remove_point(index: int) -> void`: Removes the point at index `index` from the polyline.
- `set_point_position(index: int, position: Vector2) -> void`: Overwrites the position of the point at the given `index` with the supplied `position`.

## Constants

- `LINE_JOINT_SHARP = 0 [LineJointMode]`: Makes the polyline's joints pointy, connecting the sides of the two segments by extending them until they intersect. If the rotation of a joint is too big (based on `sharp_limit`), the joint falls back to `LINE_JOINT_BEVEL` to prevent very long miters.
- `LINE_JOINT_BEVEL = 1 [LineJointMode]`: Makes the polyline's joints bevelled/chamfered, connecting the sides of the two segments with a simple line.
- `LINE_JOINT_ROUND = 2 [LineJointMode]`: Makes the polyline's joints rounded, connecting the sides of the two segments with an arc. The detail of this arc depends on `round_precision`.
- `LINE_CAP_NONE = 0 [LineCapMode]`: Draws no line cap.
- `LINE_CAP_BOX = 1 [LineCapMode]`: Draws the line cap as a box, slightly extending the first/last segment.
- `LINE_CAP_ROUND = 2 [LineCapMode]`: Draws the line cap as a semicircle attached to the first/last segment.
- `LINE_TEXTURE_NONE = 0 [LineTextureMode]`: Takes the left pixels of the texture and renders them over the whole polyline.
- `LINE_TEXTURE_TILE = 1 [LineTextureMode]`: Tiles the texture over the polyline. `CanvasItem.texture_repeat` of the `Line2D` node must be `CanvasItem.TEXTURE_REPEAT_ENABLED` or `CanvasItem.TEXTURE_REPEAT_MIRROR` for it to work properly.
- `LINE_TEXTURE_STRETCH = 2 [LineTextureMode]`: Stretches the texture across the polyline. `CanvasItem.texture_repeat` of the `Line2D` node must be `CanvasItem.TEXTURE_REPEAT_DISABLED` for best results.

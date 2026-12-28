# CSGPolygon3D (Godot 4.8)

Inherits: `CSGPrimitive3D`

Extrudes a 2D polygon shape to create a 3D mesh.

## Properties

- `depth: float = 1.0`: When `mode` is `MODE_DEPTH`, the depth of the extrusion.
- `material: Material`: Material to use for the resulting mesh. The UV maps the top half of the material to the extruded shape (U along the length of the extrusions and V around the outline of the `polygon`), the bottom-left quarter to the front end face, and the bottom-right quarter to the back end face.
- `mode: int = 0`: The `mode` used to extrude the `polygon`.
- `path_continuous_u: bool`: When `mode` is `MODE_PATH`, by default, the top half of the `material` is stretched along the entire length of the extruded shape. If `false` the top half of the material is repeated every step of the extrusion.
- `path_interval: float`: When `mode` is `MODE_PATH`, the path interval or ratio of path points to extrusions.
- `path_interval_type: int`: When `mode` is `MODE_PATH`, this will determine if the interval should be by distance (`PATH_INTERVAL_DISTANCE`) or subdivision fractions (`PATH_INTERVAL_SUBDIVIDE`).
- `path_joined: bool`: When `mode` is `MODE_PATH`, if `true` the ends of the path are joined, by adding an extrusion between the last and first points of the path.
- `path_local: bool`: When `mode` is `MODE_PATH`, if `true` the `Transform3D` of the `CSGPolygon3D` is used as the starting point for the extrusions, not the `Transform3D` of the `path_node`.
- `path_node: NodePath`: When `mode` is `MODE_PATH`, the location of the `Path3D` object used to extrude the `polygon`.
- `path_rotation: int`: When `mode` is `MODE_PATH`, the path rotation method used to rotate the `polygon` as it is extruded.
- `path_rotation_accurate: bool` *(since 4.4)*: When `mode` is `MODE_PATH`, if `true` the polygon will be rotated according to the proper tangent of the path at the sampled points. If `false` an approximation is used, which decreases in accuracy as the number of subdivisions decreases.
- `path_simplify_angle: float`: When `mode` is `MODE_PATH`, extrusions that are less than this angle, will be merged together to reduce polygon count.
- `path_u_distance: float`: When `mode` is `MODE_PATH`, this is the distance along the path, in meters, the texture coordinates will tile. When set to 0, texture coordinates will match geometry exactly with no tiling.
- `polygon: PackedVector2Array = PackedVector2Array(0, 0, 0, 1, 1, 1, 1, 0)`: The point array that defines the 2D polygon that is extruded. This can be a convex or concave polygon with 3 or more points. The polygon must `not` have any intersecting edges. Otherwise, triangulation will fail and no mesh will be generated.
- `smooth_faces: bool = false`: If `true`, applies smooth shading to the extrusions.
- `spin_degrees: float`: When `mode` is `MODE_SPIN`, the total number of degrees the `polygon` is rotated when extruding.
- `spin_sides: int`: When `mode` is `MODE_SPIN`, the number of extrusions made.

## Constants

- `MODE_DEPTH = 0 [Mode]`: The `polygon` shape is extruded along the negative Z axis.
- `MODE_SPIN = 1 [Mode]`: The `polygon` shape is extruded by rotating it around the Y axis.
- `MODE_PATH = 2 [Mode]`: The `polygon` shape is extruded along the `Path3D` specified in `path_node`.
- `PATH_ROTATION_POLYGON = 0 [PathRotation]`: The `polygon` shape is not rotated.
- `PATH_ROTATION_PATH = 1 [PathRotation]`: The `polygon` shape is rotated along the path, but it is not rotated around the path axis.
- `PATH_ROTATION_PATH_FOLLOW = 2 [PathRotation]`: The `polygon` shape follows the path and its rotations around the path axis.
- `PATH_INTERVAL_DISTANCE = 0 [PathIntervalType]`: When `mode` is set to `MODE_PATH`, `path_interval` will determine the distance, in meters, each interval of the path will extrude.
- `PATH_INTERVAL_SUBDIVIDE = 1 [PathIntervalType]`: When `mode` is set to `MODE_PATH`, `path_interval` will subdivide the polygons along the path.

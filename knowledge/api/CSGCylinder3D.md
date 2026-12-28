# CSGCylinder3D (Godot 4.8)

Inherits: `CSGPrimitive3D`

A CSG Cylinder shape.

## Properties

- `cone: bool = false`: If `true` a cone is created, the `radius` will only apply to one side.
- `height: float = 2.0`: The height of the cylinder.
- `material: Material`: The material used to render the cylinder.
- `radius: float = 0.5`: The radius of the cylinder.
- `sides: int = 8`: The number of sides of the cylinder, the higher this number the more detail there will be in the cylinder.
- `smooth_faces: bool = true`: If `true` the normals of the cylinder are set to give a smooth effect making the cylinder seem rounded. If `false` the cylinder will have a flat shaded look.

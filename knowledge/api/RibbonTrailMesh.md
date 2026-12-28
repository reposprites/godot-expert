# RibbonTrailMesh (Godot 4.8)

Inherits: `PrimitiveMesh`

Represents a straight ribbon-shaped `PrimitiveMesh` with variable width.

## Properties

- `curve: Curve`: Determines the size of the ribbon along its length. The size of a particular section segment is obtained by multiplying the baseline `size` by the value of this curve at the given distance. For values smaller than `0`, the faces will be inverted. Should be a unit `Curve`.
- `section_length: float = 0.2`: The length of a section of the ribbon.
- `section_segments: int = 3`: The number of segments in a section. The `curve` is sampled on each segment to determine its size. Higher values result in a more detailed ribbon at the cost of performance.
- `sections: int = 5`: The total number of sections on the ribbon.
- `shape: int = 1`: Determines the shape of the ribbon.
- `size: float = 1.0`: The baseline size of the ribbon. The size of a particular section segment is obtained by multiplying this size by the value of the `curve` at the given distance.

## Constants

- `SHAPE_FLAT = 0 [Shape]`: Gives the mesh a single flat face.
- `SHAPE_CROSS = 1 [Shape]`: Gives the mesh two perpendicular flat faces, making a cross shape.

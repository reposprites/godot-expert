# TubeTrailMesh (Godot 4.8)

Inherits: `PrimitiveMesh`

Represents a straight tube-shaped `PrimitiveMesh` with variable width.

## Properties

- `cap_bottom: bool = true`: If `true`, generates a cap at the bottom of the tube. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera.
- `cap_top: bool = true`: If `true`, generates a cap at the top of the tube. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera.
- `curve: Curve`: Determines the radius of the tube along its length. The radius of a particular section ring is obtained by multiplying the baseline `radius` by the value of this curve at the given distance. For values smaller than `0`, the faces will be inverted. Should be a unit `Curve`.
- `radial_steps: int = 8`: The number of sides on the tube. For example, a value of `5` means the tube will be pentagonal. Higher values result in a more detailed tube at the cost of performance.
- `radius: float = 0.5`: The baseline radius of the tube. The radius of a particular section ring is obtained by multiplying this radius by the value of the `curve` at the given distance.
- `section_length: float = 0.2`: The length of a section of the tube.
- `section_rings: int = 3`: The number of rings in a section. The `curve` is sampled on each ring to determine its radius. Higher values result in a more detailed tube at the cost of performance.
- `sections: int = 5`: The total number of sections on the tube.

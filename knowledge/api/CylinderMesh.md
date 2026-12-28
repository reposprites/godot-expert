# CylinderMesh (Godot 4.8)

Inherits: `PrimitiveMesh`

Class representing a cylindrical `PrimitiveMesh`.

## Properties

- `bottom_radius: float = 0.5`: Bottom radius of the cylinder. If set to `0.0`, the bottom faces will not be generated, resulting in a conic shape. See also `cap_bottom`.
- `cap_bottom: bool = true`: If `true`, generates a cap at the bottom of the cylinder. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera. See also `bottom_radius`.
- `cap_top: bool = true`: If `true`, generates a cap at the top of the cylinder. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera. See also `top_radius`.
- `height: float = 2.0`: Full height of the cylinder.
- `radial_segments: int = 64`: Number of radial segments on the cylinder. Higher values result in a more detailed cylinder/cone at the cost of performance.
- `rings: int = 4`: Number of edge rings along the height of the cylinder. Changing `rings` does not have any visual impact unless a shader or procedural mesh tool is used to alter the vertex data. Higher values result in more subdivisions, which can be used to create smoother-looking effects with shaders or procedural mesh tools (at the cost of performance). When not altering the vertex data using a shader or procedural mesh tool, `rings` should be kept to its default value.
- `top_radius: float = 0.5`: Top radius of the cylinder. If set to `0.0`, the top faces will not be generated, resulting in a conic shape. See also `cap_top`.

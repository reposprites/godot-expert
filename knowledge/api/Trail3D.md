# Trail3D (Godot 4.8)

Inherits: `LineBase3D`
New in 4.8

A node to draw lines behind moving objects.

## Properties

- `color: Color = Color(1, 1, 1, 1)`: The color of the trail.
- `color_gradient: Gradient`: The color gradient over the trail length.
- `emitting: bool = true`: If `true`, the trail will generate new points from its head.
- `lifetime: float = 0.2`: The lifetime of the trail when `limit_mode` is `LIMIT_MODE_LIFETIME`.
- `limit_mode: int = 0`: Whether to limit the trail by lifetime or length.
- `material: ShaderMaterial`: The material to assign to the trail mesh when `material_mode` is `LineBase3D.MATERIAL_MODE_CUSTOM`.
- `material_mode: int = 0`: The material mode for the trail.
- `max_length: float`: The maximum length of the trail when `limit_mode` is `LIMIT_MODE_MAX_LENGTH`.
- `mesh_alignment: int = 1`: Alignment of the trail. Possible options are `LineBase3D.MESH_ALIGNMENT_LOCAL` for a 3D line, and `LineBase3D.MESH_ALIGNMENT_BILLBOARD` for a billboarded line.
- `min_section_length: float = 0.2`: Minimum required distance before adding a new section.
- `pin_uv: bool = false`: If `true`, pins the UVs to their positions in space.
- `tiling_mode: int = 1`: How to tile the UVs across the length of the trail.
- `tiling_multiplier: float = 1.0`: UV multiplier across the length of the trail.
- `width: float = 0.3`: Width of the trail.
- `width_curve: Curve`: Width across the length of the trail.

## Methods

- `clear() -> void`: Clears the trail.
- `get_current_length() -> float const`: Returns the current length of the trail.

## Constants

- `LIMIT_MODE_LIFETIME = 0 [LimitMode]`: Limit the trail length in time.
- `LIMIT_MODE_MAX_LENGTH = 1 [LimitMode]`: Limit the trail length in size.
- `LIMIT_MODE_MAX = 2 [LimitMode]`: Represents the size of the `LimitMode` enum.

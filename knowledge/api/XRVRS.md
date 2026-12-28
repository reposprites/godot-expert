# XRVRS (Godot 4.8)

Inherits: `Object`
New in 4.3

Helper class for XR interfaces that generates VRS images.

## Properties

- `vrs_min_radius: float = 20.0`: The minimum radius around the focal point where full quality is guaranteed if VRS is used as a percentage of screen size.
- `vrs_render_region: Rect2i = Rect2i(0, 0, 0, 0)` *(since 4.4)*: The render region that the VRS texture will be scaled to when generated.
- `vrs_strength: float = 1.0`: The strength used to calculate the VRS density map. The greater this value, the more noticeable VRS is.

## Methods

- `make_vrs_texture(target_size: Vector2, eye_foci: PackedVector2Array) -> RID`: Generates the VRS texture based on a render `target_size` adjusted by our VRS tile size. For each eyes focal point passed in `eye_foci` a layer is created. Focal point should be in NDC.

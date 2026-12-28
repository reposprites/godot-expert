# MobileVRInterface (Godot 4.8)

Inherits: `XRInterface`

Generic mobile VR implementation.

## Properties

- `display_to_lens: float = 4.0`: The distance between the display and the lenses inside of the device in centimeters.
- `display_width: float = 14.5`: The width of the display in centimeters.
- `eye_height: float = 1.85`: The height at which the camera is placed in relation to the ground (i.e. `XROrigin3D` node).
- `iod: float = 6.0`: The interocular distance, also known as the interpupillary distance. The distance between the pupils of the left and right eye.
- `k1: float = 0.215`: The k1 lens factor is one of the two constants that define the strength of the lens used and directly influences the lens distortion effect.
- `k2: float = 0.215`: The k2 lens factor, see k1.
- `offset_rect: Rect2 = Rect2(0, 0, 1, 1)` *(since 4.3)*: Set the offset rect relative to the area being rendered. A length of 1 represents the whole rendering area on that axis.
- `oversample: float = 1.5`: The oversample setting. Because of the lens distortion we have to render our buffers at a higher resolution then the screen can natively handle. A value between 1.5 and 2.0 often provides good results but at the cost of performance.
- `vrs_min_radius: float = 20.0` *(since 4.3)*: The minimum radius around the focal point where full quality is guaranteed if VRS is used as a percentage of screen size.
- `vrs_strength: float = 1.0` *(since 4.3)*: The strength used to calculate the VRS density map. The greater this value, the more noticeable VRS is. This improves performance at the cost of quality.
- `xr_play_area_mode: int = 1`

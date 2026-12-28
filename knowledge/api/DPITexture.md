# DPITexture (Godot 4.8)

Inherits: `Texture2D`
New in 4.5

An automatically scalable `Texture2D` based on an SVG image.

## Properties

- `base_scale: float = 1.0`: Texture scale. `1.0` is the original SVG size. Higher values result in a larger image.
- `color_map: Dictionary = {}`: If set, remaps texture colors according to `Color`-`Color` map.
- `fix_alpha_border: bool = false` *(since 4.7)*: If `true`, puts pixels of the same surrounding color in transition from transparent to opaque areas. For textures displayed with bilinear filtering, this helps to reduce the outline effect when exporting images from an image editor.
- `premult_alpha: bool = false` *(since 4.7)*: An alternative to fixing darkened borders with `fix_alpha_border` is to use premultiplied alpha. By enabling this option, the texture will be converted to this format. A premultiplied alpha texture requires specific materials to be displayed correctly:
- `resource_local_to_scene: bool = false`
- `saturation: float = 1.0`: Overrides texture saturation.

## Methods

- `create_from_string(source: String, scale: float = 1.0, saturation: float = 1.0, color_map: Dictionary = {}) -> DPITexture static`: Creates a new `DPITexture` and initializes it by allocating and setting the SVG data to `source`.
- `get_scaled_rid() -> RID const`: Returns the `RID` of the texture rasterized to match the oversampling of the currently drawn canvas item.
- `get_source() -> String const`: Returns this SVG texture's source code.
- `set_size_override(size: Vector2i) -> void`: Resizes the texture to the specified dimensions.
- `set_source(source: String) -> void`: Sets this SVG texture's source code.

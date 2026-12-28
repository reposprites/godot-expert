# ResourceImporterSVG (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.5

Imports an SVG file as an automatically scalable texture for use in UI elements and 2D rendering.

## Properties

- `base_scale: float = 1.0`: Texture scale. `1.0` is the original SVG size. Higher values result in a larger image.
- `color_map: Dictionary = {}`: If set, remaps texture colors according to `Color`-`Color` map.
- `compress: bool = true`: If `true`, uses lossless compression for the SVG source.
- `fix_alpha_border: bool = false` *(since 4.7)*: If `true`, puts pixels of the same surrounding color in transition from transparent to opaque areas. For textures displayed with bilinear filtering, this helps to reduce the outline effect when exporting images from an image editor.
- `premult_alpha: bool = false` *(since 4.7)*: An alternative to fixing darkened borders with `fix_alpha_border` is to use premultiplied alpha. By enabling this option, the texture will be converted to this format. A premultiplied alpha texture requires specific materials to be displayed correctly:
- `saturation: float = 1.0`: Overrides texture saturation.

# ImageFormatLoader (Godot 4.8)

Inherits: `RefCounted`

Base class to add support for specific image formats.

## Constants

- `FLAG_NONE = 0 [LoaderFlags]`: Default loading behavior. No processing is applied to the image.
- `FLAG_FORCE_LINEAR = 1 [LoaderFlags]`: If set, the image is converted from sRGB to linear encoding.
- `FLAG_CONVERT_COLORS = 2 [LoaderFlags]`: If set, a predefined color map is applied to the image. Used when `ResourceImporterTexture.editor/convert_colors_with_editor_theme` is `true`.

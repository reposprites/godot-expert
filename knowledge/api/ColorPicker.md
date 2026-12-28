# ColorPicker (Godot 4.8)

Inherits: `VBoxContainer`

A widget that provides an interface for selecting or modifying a color.

## Properties

- `can_add_swatches: bool = true`: If `true`, it's possible to add presets under Swatches. If `false`, the button to add presets is disabled.
- `color: Color = Color(1, 1, 1, 1)`: The currently selected color.
- `color_mode: int = 0`: The currently selected color mode.
- `color_modes_visible: bool = true`: If `true`, the color mode buttons are visible.
- `deferred_mode: bool = false`: If `true`, the color will apply only after the user releases the mouse button, otherwise it will apply immediately even in mouse motion event (which can cause performance issues).
- `edit_alpha: bool = true`: If `true`, shows an alpha channel slider (opacity).
- `edit_intensity: bool = true` *(since 4.5)*: If `true`, shows an intensity slider. The intensity is applied as follows: convert the color to linear encoding, multiply it by `2 ** intensity`, and then convert it back to nonlinear sRGB encoding.
- `hex_visible: bool = true`: If `true`, the hex color code input field is visible.
- `picker_shape: int = 0`: The shape of the color space view.
- `presets_visible: bool = true`: If `true`, the Swatches and Recent Colors presets are visible.
- `sampler_visible: bool = true`: If `true`, the color sampler and color preview are visible.
- `sliders_visible: bool = true`: If `true`, the color sliders are visible.

## Methods

- `add_preset(color: Color) -> void`: Adds the given color to a list of color presets. The presets are displayed in the color picker and the user will be able to select them.
- `add_recent_preset(color: Color) -> void`: Adds the given color to a list of color recent presets so that it can be picked later. Recent presets are the colors that were picked recently, a new preset is automatically created and added to recent presets when you pick a new color.
- `erase_preset(color: Color) -> void`: Removes the given color from the list of color presets of this color picker.
- `erase_recent_preset(color: Color) -> void`: Removes the given color from the list of color recent presets of this color picker.
- `get_presets() -> PackedColorArray const`: Returns the list of colors in the presets of the color picker.
- `get_recent_presets() -> PackedColorArray const`: Returns the list of colors in the recent presets of the color picker.

## Signals

- `color_changed(color: Color)`: Emitted when the color is changed.
- `preset_added(color: Color)`: Emitted when a preset is added.
- `preset_removed(color: Color)`: Emitted when a preset is removed.

## Constants

- `MODE_RGB = 0 [ColorModeType]`: Allows editing the color with Red/Green/Blue sliders in sRGB color space.
- `MODE_HSV = 1 [ColorModeType]`: Allows editing the color with Hue/Saturation/Value sliders.
- `MODE_RAW = 2 [ColorModeType]` **deprecated** This is replaced by `MODE_LINEAR`.
- `MODE_LINEAR = 2 [ColorModeType]` *(since 4.5)*: Allows editing the color with Red/Green/Blue sliders in linear color space.
- `MODE_OKHSL = 3 [ColorModeType]`: Allows editing the color with Hue/Saturation/Lightness sliders.
- `SHAPE_HSV_RECTANGLE = 0 [PickerShapeType]`: HSV Color Model rectangle color space.
- `SHAPE_HSV_WHEEL = 1 [PickerShapeType]`: HSV Color Model rectangle color space with a wheel.
- `SHAPE_VHS_CIRCLE = 2 [PickerShapeType]`: HSV Color Model circle color space. Use Saturation as a radius.
- `SHAPE_OKHSL_CIRCLE = 3 [PickerShapeType]`: HSL OK Color Model circle color space.
- `SHAPE_NONE = 4 [PickerShapeType]`: The color space shape and the shape select button are hidden. Can't be selected from the shapes popup.
- `SHAPE_OK_HS_RECTANGLE = 5 [PickerShapeType]` *(since 4.5)*: OKHSL Color Model rectangle with constant lightness.
- `SHAPE_OK_HL_RECTANGLE = 6 [PickerShapeType]` *(since 4.5)*: OKHSL Color Model rectangle with constant saturation.

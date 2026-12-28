# Theme (Godot 4.8)

Inherits: `Resource`

A resource used for styling/skinning `Control`s and `Window`s.

## Properties

- `default_base_scale: float = 0.0`: The default base scale factor of this theme resource. Used by some controls to scale their visual properties based on the global scale factor. If this value is set to `0.0`, the global scale factor is used (see `ThemeDB.fallback_base_scale`).
- `default_font: Font`: The default font of this theme resource. Used as the default value when trying to fetch a font resource that doesn't exist in this theme or is in invalid state. If the default font is also missing or invalid, the engine fallback value is used (see `ThemeDB.fallback_font`).
- `default_font_size: int = -1`: The default font size of this theme resource. Used as the default value when trying to fetch a font size value that doesn't exist in this theme or is in invalid state. If the default font size is also missing or invalid, the engine fallback value is used (see `ThemeDB.fallback_font_size`).

## Methods

- `add_type(theme_type: StringName) -> void`: Adds an empty theme type for every valid data type.
- `clear() -> void`: Removes all the theme properties defined on the theme resource.
- `clear_color(name: StringName, theme_type: StringName) -> void`: Removes the `Color` property defined by `name` and `theme_type`, if it exists.
- `clear_constant(name: StringName, theme_type: StringName) -> void`: Removes the constant property defined by `name` and `theme_type`, if it exists.
- `clear_font(name: StringName, theme_type: StringName) -> void`: Removes the `Font` property defined by `name` and `theme_type`, if it exists.
- `clear_font_size(name: StringName, theme_type: StringName) -> void`: Removes the font size property defined by `name` and `theme_type`, if it exists.
- `clear_icon(name: StringName, theme_type: StringName) -> void`: Removes the icon property defined by `name` and `theme_type`, if it exists.
- `clear_sound(name: StringName, theme_type: StringName) -> void` *(since 4.8)*: Removes the sound property defined by `name` and `theme_type`, if it exists.
- `clear_stylebox(name: StringName, theme_type: StringName) -> void`: Removes the `StyleBox` property defined by `name` and `theme_type`, if it exists.
- `clear_theme_item(data_type: int, name: StringName, theme_type: StringName) -> void`: Removes the theme property of `data_type` defined by `name` and `theme_type`, if it exists.
- `clear_type_variation(theme_type: StringName) -> void`: Unmarks `theme_type` as being a variation of another theme type. See `set_type_variation`.
- `get_color(name: StringName, theme_type: StringName) -> Color const`: Returns the `Color` property defined by `name` and `theme_type`, if it exists.
- `get_color_list(theme_type: String) -> PackedStringArray const`: Returns a list of names for `Color` properties defined with `theme_type`. Use `get_color_type_list` to get a list of possible theme type names.
- `get_color_type_list() -> PackedStringArray const`: Returns a list of all unique theme type names for `Color` properties. Use `get_type_list` to get a list of all unique theme types.
- `get_constant(name: StringName, theme_type: StringName) -> int const`: Returns the constant property defined by `name` and `theme_type`, if it exists.
- `get_constant_list(theme_type: String) -> PackedStringArray const`: Returns a list of names for constant properties defined with `theme_type`. Use `get_constant_type_list` to get a list of possible theme type names.
- `get_constant_type_list() -> PackedStringArray const`: Returns a list of all unique theme type names for constant properties. Use `get_type_list` to get a list of all unique theme types.
- `get_font(name: StringName, theme_type: StringName) -> Font const`: Returns the `Font` property defined by `name` and `theme_type`, if it exists.
- `get_font_list(theme_type: String) -> PackedStringArray const`: Returns a list of names for `Font` properties defined with `theme_type`. Use `get_font_type_list` to get a list of possible theme type names.
- `get_font_size(name: StringName, theme_type: StringName) -> int const`: Returns the font size property defined by `name` and `theme_type`, if it exists.
- `get_font_size_list(theme_type: String) -> PackedStringArray const`: Returns a list of names for font size properties defined with `theme_type`. Use `get_font_size_type_list` to get a list of possible theme type names.
- `get_font_size_type_list() -> PackedStringArray const`: Returns a list of all unique theme type names for font size properties. Use `get_type_list` to get a list of all unique theme types.
- `get_font_type_list() -> PackedStringArray const`: Returns a list of all unique theme type names for `Font` properties. Use `get_type_list` to get a list of all unique theme types.
- `get_icon(name: StringName, theme_type: StringName) -> Texture2D const`: Returns the icon property defined by `name` and `theme_type`, if it exists.
- `get_icon_list(theme_type: String) -> PackedStringArray const`: Returns a list of names for icon properties defined with `theme_type`. Use `get_icon_type_list` to get a list of possible theme type names.
- `get_icon_type_list() -> PackedStringArray const`: Returns a list of all unique theme type names for icon properties. Use `get_type_list` to get a list of all unique theme types.
- `get_sound(name: StringName, theme_type: StringName) -> AudioStream const` *(since 4.8)*: Returns the sound property defined by `name` and `theme_type`, if it exists.
- `get_sound_list(theme_type: String) -> PackedStringArray const` *(since 4.8)*: Returns a list of names for sound properties defined with `theme_type`. Use `get_sound_type_list` to get a list of possible theme type names.
- `get_sound_type_list() -> PackedStringArray const` *(since 4.8)*: Returns a list of all unique theme type names for sound properties. Use `get_type_list` to get a list of all unique theme types.
- `get_stylebox(name: StringName, theme_type: StringName) -> StyleBox const`: Returns the `StyleBox` property defined by `name` and `theme_type`, if it exists.
- `get_stylebox_list(theme_type: String) -> PackedStringArray const`: Returns a list of names for `StyleBox` properties defined with `theme_type`. Use `get_stylebox_type_list` to get a list of possible theme type names.
- `get_stylebox_type_list() -> PackedStringArray const`: Returns a list of all unique theme type names for `StyleBox` properties. Use `get_type_list` to get a list of all unique theme types.
- `get_theme_item(data_type: int, name: StringName, theme_type: StringName) -> Variant const`: Returns the theme property of `data_type` defined by `name` and `theme_type`, if it exists.
- `get_theme_item_list(data_type: int, theme_type: String) -> PackedStringArray const`: Returns a list of names for properties of `data_type` defined with `theme_type`. Use `get_theme_item_type_list` to get a list of possible theme type names.
- `get_theme_item_type_list(data_type: int) -> PackedStringArray const`: Returns a list of all unique theme type names for `data_type` properties. Use `get_type_list` to get a list of all unique theme types.
- `get_type_list() -> PackedStringArray const`: Returns a list of all unique theme type names. Use the appropriate `get_*_type_list` method to get a list of unique theme types for a single data type.
- `get_type_variation_base(theme_type: StringName) -> StringName const`: Returns the name of the base theme type if `theme_type` is a valid variation type. Returns an empty string otherwise.
- `get_type_variation_list(base_type: StringName) -> PackedStringArray const`: Returns a list of all type variations for the given `base_type`.
- `has_color(name: StringName, theme_type: StringName) -> bool const`: Returns `true` if the `Color` property defined by `name` and `theme_type` exists.
- `has_constant(name: StringName, theme_type: StringName) -> bool const`: Returns `true` if the constant property defined by `name` and `theme_type` exists.
- `has_default_base_scale() -> bool const`: Returns `true` if `default_base_scale` has a valid value.
- `has_default_font() -> bool const`: Returns `true` if `default_font` has a valid value.
- `has_default_font_size() -> bool const`: Returns `true` if `default_font_size` has a valid value.
- `has_font(name: StringName, theme_type: StringName) -> bool const`: Returns `true` if the `Font` property defined by `name` and `theme_type` exists, or if the default theme font is set up (see `has_default_font`).
- `has_font_size(name: StringName, theme_type: StringName) -> bool const`: Returns `true` if the font size property defined by `name` and `theme_type` exists, or if the default theme font size is set up (see `has_default_font_size`).
- `has_icon(name: StringName, theme_type: StringName) -> bool const`: Returns `true` if the icon property defined by `name` and `theme_type` exists.
- `has_sound(name: StringName, theme_type: StringName) -> bool const` *(since 4.8)*: Returns `true` if the sound property defined by `name` and `theme_type` exists.
- `has_stylebox(name: StringName, theme_type: StringName) -> bool const`: Returns `true` if the `StyleBox` property defined by `name` and `theme_type` exists.
- `has_theme_item(data_type: int, name: StringName, theme_type: StringName) -> bool const`: Returns `true` if the theme property of `data_type` defined by `name` and `theme_type` exists.
- `is_type_variation(theme_type: StringName, base_type: StringName) -> bool const`: Returns `true` if `theme_type` is marked as a variation of `base_type`.
- `merge_with(other: Theme) -> void`: Adds missing and overrides existing definitions with values from the `other` theme resource.
- `remove_type(theme_type: StringName) -> void`: Removes the theme type, gracefully discarding defined theme items. If the type is a variation, this information is also erased. If the type is a base for type variations, those variations lose their base.
- `rename_color(old_name: StringName, name: StringName, theme_type: StringName) -> void`: Renames the `Color` property defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_constant(old_name: StringName, name: StringName, theme_type: StringName) -> void`: Renames the constant property defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_font(old_name: StringName, name: StringName, theme_type: StringName) -> void`: Renames the `Font` property defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_font_size(old_name: StringName, name: StringName, theme_type: StringName) -> void`: Renames the font size property defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_icon(old_name: StringName, name: StringName, theme_type: StringName) -> void`: Renames the icon property defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_sound(old_name: StringName, name: StringName, theme_type: StringName) -> void` *(since 4.8)*: Renames the sound property defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_stylebox(old_name: StringName, name: StringName, theme_type: StringName) -> void`: Renames the `StyleBox` property defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_theme_item(data_type: int, old_name: StringName, name: StringName, theme_type: StringName) -> void`: Renames the theme property of `data_type` defined by `old_name` and `theme_type` to `name`, if it exists.
- `rename_type(old_theme_type: StringName, theme_type: StringName) -> void` *(since 4.5)*: Renames the theme type `old_theme_type` to `theme_type`, if the old type exists and the new one doesn't exist.
- `set_color(name: StringName, theme_type: StringName, color: Color) -> void`: Creates or changes the value of the `Color` property defined by `name` and `theme_type`. Use `clear_color` to remove the property.
- `set_constant(name: StringName, theme_type: StringName, constant: int) -> void`: Creates or changes the value of the constant property defined by `name` and `theme_type`. Use `clear_constant` to remove the property.
- `set_font(name: StringName, theme_type: StringName, font: Font) -> void`: Creates or changes the value of the `Font` property defined by `name` and `theme_type`. Use `clear_font` to remove the property.
- `set_font_size(name: StringName, theme_type: StringName, font_size: int) -> void`: Creates or changes the value of the font size property defined by `name` and `theme_type`. Use `clear_font_size` to remove the property.
- `set_icon(name: StringName, theme_type: StringName, texture: Texture2D) -> void`: Creates or changes the value of the icon property defined by `name` and `theme_type`. Use `clear_icon` to remove the property.
- `set_sound(name: StringName, theme_type: StringName, sound: AudioStream) -> void` *(since 4.8)*: Creates or changes the value of the sound property defined by `name` and `theme_type`. Use `clear_sound` to remove the property.
- `set_stylebox(name: StringName, theme_type: StringName, texture: StyleBox) -> void`: Creates or changes the value of the `StyleBox` property defined by `name` and `theme_type`. Use `clear_stylebox` to remove the property.
- `set_theme_item(data_type: int, name: StringName, theme_type: StringName, value: Variant) -> void`: Creates or changes the value of the theme property of `data_type` defined by `name` and `theme_type`. Use `clear_theme_item` to remove the property.
- `set_type_variation(theme_type: StringName, base_type: StringName) -> void`: Marks `theme_type` as a variation of `base_type`.

## Constants

- `DATA_TYPE_COLOR = 0 [DataType]`: Theme's `Color` item type.
- `DATA_TYPE_CONSTANT = 1 [DataType]`: Theme's constant item type.
- `DATA_TYPE_FONT = 2 [DataType]`: Theme's `Font` item type.
- `DATA_TYPE_FONT_SIZE = 3 [DataType]`: Theme's font size item type.
- `DATA_TYPE_ICON = 4 [DataType]`: Theme's icon `Texture2D` item type.
- `DATA_TYPE_STYLEBOX = 5 [DataType]`: Theme's `StyleBox` item type.
- `DATA_TYPE_SOUND = 6 [DataType]` *(since 4.8)*: Theme's `AudioStream` item type.
- `DATA_TYPE_MAX = 7 [DataType]`: Maximum value for the DataType enum.

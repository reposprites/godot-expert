# ThemeDB (Godot 4.8)

Inherits: `Object`

A singleton that provides access to static information about `Theme` resources used by the engine and by your project.

## Properties

- `fallback_base_scale: float = 1.0`: The fallback base scale factor of every `Control` node and `Theme` resource. Used when no other value is available to the control.
- `fallback_font: Font`: The fallback font of every `Control` node and `Theme` resource. Used when no other value is available to the control.
- `fallback_font_size: int = 16`: The fallback font size of every `Control` node and `Theme` resource. Used when no other value is available to the control.
- `fallback_icon: Texture2D`: The fallback icon of every `Control` node and `Theme` resource. Used when no other value is available to the control.
- `fallback_sound: AudioStream` *(since 4.8)*: The fallback sound of every `Control` node and `Theme` resource. Used when no other value is available to the control.
- `fallback_stylebox: StyleBox`: The fallback stylebox of every `Control` node and `Theme` resource. Used when no other value is available to the control.

## Methods

- `get_default_theme() -> Theme`: Returns a reference to the default engine `Theme`. This theme resource is responsible for the out-of-the-box look of `Control` nodes and cannot be overridden.
- `get_project_theme() -> Theme`: Returns a reference to the custom project `Theme`. This theme resources allows to override the default engine theme for every control node in the project.

## Signals

- `fallback_changed()`: Emitted when one of the fallback values had been changed. Use it to refresh the look of controls that may rely on the fallback theme items.

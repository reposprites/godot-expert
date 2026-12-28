# EditorResourceTooltipPlugin (Godot 4.8)

Inherits: `RefCounted`
New in 4.1

A plugin that advanced tooltip for its handled resource type.

## Methods

- `_handles(type: String) -> bool virtual const`: Return `true` if the plugin is going to handle the given `Resource` `type`.
- `_make_tooltip_for_path(path: String, metadata: Dictionary, base: Control) -> Control virtual const`: Create and return a tooltip that will be displayed when the user hovers a resource under the given `path` in filesystem dock.
- `request_thumbnail(path: String, control: TextureRect) -> void const`: Requests a thumbnail for the given `TextureRect`. The thumbnail is created asynchronously by `EditorResourcePreview` and automatically set when available.

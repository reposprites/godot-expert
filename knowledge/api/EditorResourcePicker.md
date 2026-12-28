# EditorResourcePicker (Godot 4.8)

Inherits: `HBoxContainer`

Godot editor's control for selecting `Resource` type properties.

## Properties

- `base_type: String = ""`: The base type of allowed resource types. Can be a comma-separated list of several options.
- `editable: bool = true`: If `true`, the value can be selected and edited.
- `edited_resource: Resource`: The edited resource value.
- `toggle_mode: bool = false`: If `true`, the main button with the resource preview works in the toggle mode. Use `set_toggle_pressed` to manually set the state.

## Methods

- `_handle_menu_selected(id: int) -> bool virtual`: This virtual method can be implemented to handle context menu items not handled by default. See `_set_create_options`.
- `_set_create_options(menu_node: Object) -> void virtual`: This virtual method is called when updating the context menu of an `editable` `EditorResourcePicker`. Implement this method to override the "New" items section with your own options. `menu_node` is a reference to the `PopupMenu` node.
- `get_allowed_types() -> PackedStringArray const`: Returns a list of all allowed types and subtypes corresponding to the `base_type`. If the `base_type` is empty, an empty list is returned.
- `set_toggle_pressed(pressed: bool) -> void`: Sets the toggle mode state for the main button. Works only if `toggle_mode` is set to `true`.

## Signals

- `resource_changed(resource: Resource)`: Emitted when the value of the edited resource was changed.
- `resource_selected(resource: Resource, inspect: bool)`: Emitted when the resource value was set and user clicked to edit it. When `inspect` is `true`, the signal was caused by the context menu "Edit" or "Inspect" option.

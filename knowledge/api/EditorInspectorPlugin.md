# EditorInspectorPlugin (Godot 4.8)

Inherits: `RefCounted`

Plugin for adding custom property editors on the inspector.

## Methods

- `_can_handle(object: Object) -> bool virtual const`: Returns `true` if this object can be handled by this plugin.
- `_parse_begin(object: Object) -> void virtual`: Called to allow adding controls at the beginning of the property list for `object`.
- `_parse_category(object: Object, category: String) -> void virtual`: Called to allow adding controls at the beginning of a category in the property list for `object`.
- `_parse_end(object: Object) -> void virtual`: Called to allow adding controls at the end of the property list for `object`.
- `_parse_group(object: Object, group: String) -> void virtual`: Called to allow adding controls at the beginning of a group or a sub-group in the property list for `object`.
- `_parse_property(object: Object, type: int, name: String, hint_type: int, hint_string: String, usage_flags: int, wide: bool) -> bool virtual`: Called to allow adding property-specific editors to the property list for `object`. The added editor control must extend `EditorProperty`. Returning `true` removes the built-in editor for this property, otherwise allows to insert a custom editor before the built-in one.
- `add_custom_control(control: Control) -> void`: Adds a custom control, which is not necessarily a property editor.
- `add_property_editor(property: String, editor: Control, add_to_end: bool = false, label: String = "") -> void`: Adds a property editor for an individual property. The `editor` control must extend `EditorProperty`.
- `add_property_editor_for_multiple_properties(label: String, properties: PackedStringArray, editor: Control) -> void`: Adds an editor that allows modifying multiple properties. The `editor` control must extend `EditorProperty`.

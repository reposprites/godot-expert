# EditorInspector (Godot 4.8)

Inherits: `ScrollContainer`

A control used to edit properties of an object.

## Properties

- `draw_focus_border: bool = true` *(since 4.4)*
- `focus_mode: int = 2` *(since 4.4)*
- `follow_focus: bool = true` *(since 4.4)*
- `horizontal_scroll_mode: int = 0`

## Methods

- `collapse_all_folding() -> void` *(since 4.7)*: Collapses all foldable sections.
- `create_default_inspector(filter_line_edit: LineEdit = null) -> EditorInspector static` *(since 4.7)*: Creates an inspector with the same configuration as the one used in the editor's Inspector dock. When passing a `LineEdit` into `filter_line_edit`, the inspector will filter its properties based on `LineEdit.text` whenever `LineEdit.text_changed` is emitted.
- `edit(object: Object) -> void` *(since 4.4)*: Shows the properties of the given `object` in this inspector for editing. To clear the inspector, call this method with `null`.
- `expand_all_folding() -> void` *(since 4.7)*: Expands all foldable sections.
- `expand_revertable() -> void` *(since 4.7)*: Expands only the foldable sections that contain a revertable (i.e. non-default) property.
- `get_edited_object() -> Object` *(since 4.2)*: Returns the object currently selected in this inspector.
- `get_property_clipboard() -> Variant static` *(since 4.8)*: Gets the value currently in the property clipboard.
- `get_selected_path() -> String const`: Gets the path of the currently selected property.
- `instantiate_property_editor(object: Object, type: int, path: String, hint: int, hint_text: String, usage: int, wide: bool = false) -> EditorProperty static` *(since 4.4)*: Creates a property editor that can be used by plugin UI to edit the specified property of an `object`.
- `set_property_clipboard(value: Variant) -> void static` *(since 4.8)*: Sets the property clipboard's content to the given value.

## Signals

- `edited_object_changed()`: Emitted when the object being edited by the inspector has changed.
- `object_id_selected(id: int)`: Emitted when the Edit button of an `Object` has been pressed in the inspector. This is mainly used in the remote scene tree Inspector.
- `property_deleted(property: String)`: Emitted when a property is removed from the inspector.
- `property_edited(property: String)`: Emitted when a property is edited in the inspector.
- `property_keyed(property: String, value: Variant, advance: bool)`: Emitted when a property is keyed in the inspector. Properties can be keyed by clicking the "key" icon next to a property when the Animation panel is toggled.
- `property_selected(property: String)`: Emitted when a property is selected in the inspector.
- `property_toggled(property: String, checked: bool)`: Emitted when a boolean property is toggled in the inspector.
- `resource_selected(resource: Resource, path: String)`: Emitted when a resource is selected in the inspector.
- `restart_requested()`: Emitted when a property that requires a restart to be applied is edited in the inspector. This is only used in the Project Settings and Editor Settings.

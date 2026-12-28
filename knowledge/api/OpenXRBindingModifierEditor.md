# OpenXRBindingModifierEditor (Godot 4.8)

Inherits: `PanelContainer`
New in 4.4

Binding modifier editor.

## Methods

- `get_binding_modifier() -> OpenXRBindingModifier const`: Returns the `OpenXRBindingModifier` currently being edited.
- `setup(action_map: OpenXRActionMap, binding_modifier: OpenXRBindingModifier) -> void`: Setup this editor for the provided `action_map` and `binding_modifier`.

## Signals

- `binding_modifier_removed(binding_modifier_editor: Object)`: Signal emitted when the user presses the delete binding modifier button for this modifier.

## Removed (do NOT use, old AI training data may still suggest these)

- `size_flags_horizontal: int = 3` (last seen in 4.6)

# OpenXRInteractionProfile (Godot 4.8)

Inherits: `Resource`

Suggested bindings object for OpenXR.

## Properties

- `binding_modifiers: Array = []` *(since 4.4)*: Binding modifiers for this interaction profile.
- `bindings: Array = []`: Action bindings for this interaction profile.
- `interaction_profile_path: String = ""`: The interaction profile path identifying the XR device.

## Methods

- `get_binding(index: int) -> OpenXRIPBinding const`: Retrieve the binding at this index.
- `get_binding_count() -> int const`: Get the number of bindings in this interaction profile.
- `get_binding_modifier(index: int) -> OpenXRIPBindingModifier const` *(since 4.4)*: Get the `OpenXRBindingModifier` at this index.
- `get_binding_modifier_count() -> int const` *(since 4.4)*: Get the number of binding modifiers in this interaction profile.

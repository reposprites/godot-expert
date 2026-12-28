# OpenXRIPBinding (Godot 4.8)

Inherits: `Resource`

Defines a binding between an `OpenXRAction` and an XR input or output.

## Properties

- `action: OpenXRAction`: `OpenXRAction` that is bound to `binding_path`.
- `binding_modifiers: Array = []` *(since 4.4)*: Binding modifiers for this binding.
- `binding_path: String = ""` *(since 4.4)*: Binding path that defines the input or output bound to `action`.
- `paths: PackedStringArray` **deprecated** Use `binding_path` instead.: Paths that define the inputs or outputs bound on the device.

## Methods

- `add_path(path: String) -> void` **deprecated** Binding is for a single path.: Add an input/output path to this binding.
- `get_binding_modifier(index: int) -> OpenXRActionBindingModifier const` *(since 4.4)*: Get the `OpenXRBindingModifier` at this index.
- `get_binding_modifier_count() -> int const` *(since 4.4)*: Get the number of binding modifiers for this binding.
- `get_path_count() -> int const` **deprecated** Binding is for a single path.: Get the number of input/output paths in this binding.
- `has_path(path: String) -> bool const` **deprecated** Binding is for a single path.: Returns `true` if this input/output path is part of this binding.
- `remove_path(path: String) -> void` **deprecated** Binding is for a single path.: Removes this input/output path from this binding.

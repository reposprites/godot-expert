# EditorResourceConversionPlugin (Godot 4.8)

Inherits: `RefCounted`

Plugin for adding custom converters from one resource format to another in the editor resource picker context menu; for example, converting a `StandardMaterial3D` to a `ShaderMaterial`.

## Methods

- `_convert(resource: Resource) -> Resource virtual const`: Takes an input `Resource` and converts it to the type given in `_converts_to`. The returned `Resource` is the result of the conversion, and the input `Resource` remains unchanged.
- `_converts_to() -> String virtual const`: Returns the class name of the target type of `Resource` that this plugin converts source resources to.
- `_handles(resource: Resource) -> bool virtual const`: Called to determine whether a particular `Resource` can be converted to the target resource type by this plugin.

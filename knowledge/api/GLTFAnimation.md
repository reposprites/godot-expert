# GLTFAnimation (Godot 4.8)

Inherits: `Resource`



## Properties

- `loop: bool = false`
- `original_name: String = ""` *(since 4.3)*: The original name of the animation.

## Methods

- `get_additional_data(extension_name: StringName) -> Variant` *(since 4.3)*: Gets additional arbitrary data in this `GLTFAnimation` instance. This can be used to keep per-node state data in `GLTFDocumentExtension` classes, which is important because they are stateless.
- `set_additional_data(extension_name: StringName, additional_data: Variant) -> void` *(since 4.3)*: Sets additional arbitrary data in this `GLTFAnimation` instance. This can be used to keep per-node state data in `GLTFDocumentExtension` classes, which is important because they are stateless.

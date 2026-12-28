# Marshalls (Godot 4.8)

Inherits: `Object`

Data transformation (marshaling) and encoding helpers.

## Methods

- `base64_to_raw(base64_str: String) -> PackedByteArray`: Returns a decoded `PackedByteArray` corresponding to the Base64-encoded string `base64_str`.
- `base64_to_utf8(base64_str: String) -> String`: Returns a decoded string corresponding to the Base64-encoded string `base64_str`.
- `base64_to_variant(base64_str: String, allow_objects: bool = false) -> Variant`: Returns a decoded `Variant` corresponding to the Base64-encoded string `base64_str`. If `allow_objects` is `true`, decoding objects is allowed.
- `raw_to_base64(array: PackedByteArray) -> String`: Returns a Base64-encoded string of a given `PackedByteArray`.
- `utf8_to_base64(utf8_str: String) -> String`: Returns a Base64-encoded string of the UTF-8 string `utf8_str`.
- `variant_to_base64(variant: Variant, full_objects: bool = false) -> String`: Returns a Base64-encoded string of the `Variant` `variant`. If `full_objects` is `true`, encoding objects is allowed (and can potentially include code).

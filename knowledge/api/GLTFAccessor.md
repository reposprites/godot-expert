# GLTFAccessor (Godot 4.8)

Inherits: `Resource`

Represents a glTF accessor.

## Properties

- `accessor_type: int = 0` *(since 4.3)*: The glTF accessor type, as an enum.
- `buffer_view: int = -1`: The index of the buffer view this accessor is referencing. If `-1`, this accessor is not referencing any buffer view.
- `byte_offset: int = 0`: The offset relative to the start of the buffer view in bytes.
- `component_type: int = 0`: The glTF component type as an enum. See `GLTFComponentType` for possible values. Within the core glTF specification, a value of 5125 or "UNSIGNED_INT" must not be used for any accessor that is not referenced by mesh.primitive.indices.
- `count: int = 0`: The number of elements referenced by this accessor.
- `max: PackedFloat64Array = PackedFloat64Array()`: Maximum value of each component in this accessor.
- `min: PackedFloat64Array = PackedFloat64Array()`: Minimum value of each component in this accessor.
- `normalized: bool = false`: Specifies whether integer data values are normalized before usage.
- `sparse_count: int = 0`: Number of deviating accessor values stored in the sparse array.
- `sparse_indices_buffer_view: int = 0`: The index of the buffer view with sparse indices. The referenced buffer view MUST NOT have its target or byteStride properties defined. The buffer view and the optional byteOffset MUST be aligned to the componentType byte length.
- `sparse_indices_byte_offset: int = 0`: The offset relative to the start of the buffer view in bytes.
- `sparse_indices_component_type: int = 0`: The indices component data type as an enum. Possible values are 5121 for "UNSIGNED_BYTE", 5123 for "UNSIGNED_SHORT", and 5125 for "UNSIGNED_INT".
- `sparse_values_buffer_view: int = 0`: The index of the bufferView with sparse values. The referenced buffer view MUST NOT have its target or byteStride properties defined.
- `sparse_values_byte_offset: int = 0`: The offset relative to the start of the bufferView in bytes.
- `type: int` **deprecated** Use `accessor_type` instead.: The glTF accessor type, as an `. Possible values are `0` for "SCALAR", `1` for "VEC2", `2` for "VEC3", `3` for "VEC4", `4` for "MAT2", `5` for "MAT3", and `6` for "MAT4".

## Methods

- `from_dictionary(dictionary: Dictionary) -> GLTFAccessor static` *(since 4.6)*: Creates a new GLTFAccessor instance by parsing the given `Dictionary`.
- `to_dictionary() -> Dictionary const` *(since 4.6)*: Serializes this GLTFAccessor instance into a `Dictionary`.

## Constants

- `TYPE_SCALAR = 0 [GLTFAccessorType]` *(since 4.3)*: Accessor type "SCALAR". For the glTF object model, this can be used to map to a single float, int, or bool value, or a float array.
- `TYPE_VEC2 = 1 [GLTFAccessorType]` *(since 4.3)*: Accessor type "VEC2". For the glTF object model, this maps to "float2", represented in the glTF JSON as an array of two floats.
- `TYPE_VEC3 = 2 [GLTFAccessorType]` *(since 4.3)*: Accessor type "VEC3". For the glTF object model, this maps to "float3", represented in the glTF JSON as an array of three floats.
- `TYPE_VEC4 = 3 [GLTFAccessorType]` *(since 4.3)*: Accessor type "VEC4". For the glTF object model, this maps to "float4", represented in the glTF JSON as an array of four floats.
- `TYPE_MAT2 = 4 [GLTFAccessorType]` *(since 4.3)*: Accessor type "MAT2". For the glTF object model, this maps to "float2x2", represented in the glTF JSON as an array of four floats.
- `TYPE_MAT3 = 5 [GLTFAccessorType]` *(since 4.3)*: Accessor type "MAT3". For the glTF object model, this maps to "float3x3", represented in the glTF JSON as an array of nine floats.
- `TYPE_MAT4 = 6 [GLTFAccessorType]` *(since 4.3)*: Accessor type "MAT4". For the glTF object model, this maps to "float4x4", represented in the glTF JSON as an array of sixteen floats.
- `COMPONENT_TYPE_NONE = 0 [GLTFComponentType]` *(since 4.4)*: Component type "NONE". This is not a valid component type, and is used to indicate that the component type is not set.
- `COMPONENT_TYPE_SIGNED_BYTE = 5120 [GLTFComponentType]` *(since 4.4)*: Component type "BYTE". The value is `0x1400` which comes from OpenGL. This indicates data is stored in 1-byte or 8-bit signed integers. This is a core part of the glTF specification.
- `COMPONENT_TYPE_UNSIGNED_BYTE = 5121 [GLTFComponentType]` *(since 4.4)*: Component type "UNSIGNED_BYTE". The value is `0x1401` which comes from OpenGL. This indicates data is stored in 1-byte or 8-bit unsigned integers. This is a core part of the glTF specification.
- `COMPONENT_TYPE_SIGNED_SHORT = 5122 [GLTFComponentType]` *(since 4.4)*: Component type "SHORT". The value is `0x1402` which comes from OpenGL. This indicates data is stored in 2-byte or 16-bit signed integers. This is a core part of the glTF specification.
- `COMPONENT_TYPE_UNSIGNED_SHORT = 5123 [GLTFComponentType]` *(since 4.4)*: Component type "UNSIGNED_SHORT". The value is `0x1403` which comes from OpenGL. This indicates data is stored in 2-byte or 16-bit unsigned integers. This is a core part of the glTF specification.
- `COMPONENT_TYPE_SIGNED_INT = 5124 [GLTFComponentType]` *(since 4.4)*: Component type "INT". The value is `0x1404` which comes from OpenGL. This indicates data is stored in 4-byte or 32-bit signed integers. This is NOT a core part of the glTF specification, and may not be supported by all glTF importers. May be used by some extensions including `KHR_interactivity`.
- `COMPONENT_TYPE_UNSIGNED_INT = 5125 [GLTFComponentType]` *(since 4.4)*: Component type "UNSIGNED_INT". The value is `0x1405` which comes from OpenGL. This indicates data is stored in 4-byte or 32-bit unsigned integers. This is a core part of the glTF specification.
- `COMPONENT_TYPE_SINGLE_FLOAT = 5126 [GLTFComponentType]` *(since 4.4)*: Component type "FLOAT". The value is `0x1406` which comes from OpenGL. This indicates data is stored in 4-byte or 32-bit floating-point numbers. This is a core part of the glTF specification.
- `COMPONENT_TYPE_DOUBLE_FLOAT = 5130 [GLTFComponentType]` *(since 4.4)*: Component type "DOUBLE". The value is `0x140A` which comes from OpenGL. This indicates data is stored in 8-byte or 64-bit floating-point numbers. This is NOT a core part of the glTF specification, and may not be supported by all glTF importers. May be used by some extensions including `KHR_interactivity`.
- `COMPONENT_TYPE_HALF_FLOAT = 5131 [GLTFComponentType]` *(since 4.4)*: Component type "HALF_FLOAT". The value is `0x140B` which comes from OpenGL. This indicates data is stored in 2-byte or 16-bit floating-point numbers. This is NOT a core part of the glTF specification, and may not be supported by all glTF importers. May be used by some extensions including `KHR_interactivity`.
- `COMPONENT_TYPE_SIGNED_LONG = 5134 [GLTFComponentType]` *(since 4.4)*: Component type "LONG". The value is `0x140E` which comes from OpenGL. This indicates data is stored in 8-byte or 64-bit signed integers. This is NOT a core part of the glTF specification, and may not be supported by all glTF importers. May be used by some extensions including `KHR_interactivity`.
- `COMPONENT_TYPE_UNSIGNED_LONG = 5135 [GLTFComponentType]` *(since 4.4)*: Component type "UNSIGNED_LONG". The value is `0x140F` which comes from OpenGL. This indicates data is stored in 8-byte or 64-bit unsigned integers. This is NOT a core part of the glTF specification, and may not be supported by all glTF importers. May be used by some extensions including `KHR_interactivity`.

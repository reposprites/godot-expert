# GLTFBufferView (Godot 4.8)

Inherits: `Resource`

Represents a glTF buffer view.

## Properties

- `buffer: int = -1`: The index of the buffer this buffer view is referencing. If `-1`, this buffer view is not referencing any buffer.
- `byte_length: int = 0`: The length, in bytes, of this buffer view. If `0`, this buffer view is empty.
- `byte_offset: int = 0`: The offset, in bytes, from the start of the buffer to the start of this buffer view.
- `byte_stride: int = -1`: The stride, in bytes, between interleaved data. If `-1`, this buffer view is not interleaved.
- `indices: bool = false`: `true` if the GLTFBufferView's OpenGL GPU buffer type is an `ELEMENT_ARRAY_BUFFER` used for vertex indices (integer constant `34963`). `false` if the buffer type is any other value. See `Buffers, BufferViews, and Accessors` for possible values. This property is set on import and used on export.
- `vertex_attributes: bool = false` *(since 4.3)*: `true` if the GLTFBufferView's OpenGL GPU buffer type is an `ARRAY_BUFFER` used for vertex attributes (integer constant `34962`). `false` if the buffer type is any other value. See `Buffers, BufferViews, and Accessors` for possible values. This property is set on import and used on export.

## Methods

- `from_dictionary(dictionary: Dictionary) -> GLTFBufferView static` *(since 4.6)*: Creates a new GLTFBufferView instance by parsing the given `Dictionary`.
- `load_buffer_view_data(state: GLTFState) -> PackedByteArray const` *(since 4.3)*: Loads the buffer view data from the buffer referenced by this buffer view in the given `GLTFState`. Interleaved data with a byte stride is not yet supported by this method. The data is returned as a `PackedByteArray`.
- `to_dictionary() -> Dictionary const` *(since 4.6)*: Serializes this GLTFBufferView instance into a `Dictionary`.

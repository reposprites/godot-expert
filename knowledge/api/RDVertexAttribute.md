# RDVertexAttribute (Godot 4.8)

Inherits: `RefCounted`

Vertex attribute (used by `RenderingDevice`).

## Properties

- `binding: int = 4294967295` *(since 4.6)*: The index of the buffer in the vertex buffer array to bind this vertex attribute. When set to `-1`, it defaults to the index of the attribute.
- `format: int = 232`: The way that this attribute's data is interpreted when sent to a shader.
- `frequency: int = 0`: The rate at which this attribute is pulled from its vertex buffer.
- `location: int = 0`: The location in the shader that this attribute is bound to.
- `offset: int = 0`: The number of bytes between the start of the vertex buffer and the first instance of this attribute.
- `stride: int = 0`: The number of bytes between the starts of consecutive instances of this attribute.

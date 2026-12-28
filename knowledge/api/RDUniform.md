# RDUniform (Godot 4.8)

Inherits: `RefCounted`

Shader uniform (used by `RenderingDevice`).

## Properties

- `binding: int = 0`: The uniform's binding.
- `uniform_type: int = 3`: The uniform's data type.

## Methods

- `add_id(id: RID) -> void`: Binds the given id to the uniform. The data associated with the id is then used when the uniform is passed to a shader.
- `clear_ids() -> void`: Unbinds all ids currently bound to the uniform.
- `get_ids() -> RID[] const`: Returns an array of all ids currently bound to the uniform.

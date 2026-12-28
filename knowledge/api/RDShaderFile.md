# RDShaderFile (Godot 4.8)

Inherits: `Resource`

Compiled shader file in SPIR-V form (used by `RenderingDevice`). Not to be confused with Godot's own `Shader`.

## Properties

- `base_error: String = ""`: The base compilation error message, which indicates errors not related to a specific shader stage if non-empty. If empty, shader compilation is not necessarily successful (check `RDShaderSPIRV`'s error message members).

## Methods

- `get_spirv(version: StringName = &"") -> RDShaderSPIRV const`: Returns the SPIR-V intermediate representation for the specified shader `version`.
- `get_version_list() -> StringName[] const`: Returns the list of compiled versions for this shader.
- `set_bytecode(bytecode: RDShaderSPIRV, version: StringName = &"") -> void`: Sets the SPIR-V `bytecode` that will be compiled for the specified `version`.

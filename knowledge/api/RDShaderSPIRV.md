# RDShaderSPIRV (Godot 4.8)

Inherits: `Resource`

SPIR-V intermediate representation as part of an `RDShaderFile` (used by `RenderingDevice`).

## Properties

- `bytecode_any_hit: PackedByteArray = PackedByteArray()` *(since 4.7)*: The SPIR-V bytecode for the any hit shader stage.
- `bytecode_closest_hit: PackedByteArray = PackedByteArray()` *(since 4.7)*: The SPIR-V bytecode for the closest hit shader stage.
- `bytecode_compute: PackedByteArray = PackedByteArray()`: The SPIR-V bytecode for the compute shader stage.
- `bytecode_fragment: PackedByteArray = PackedByteArray()`: The SPIR-V bytecode for the fragment shader stage.
- `bytecode_intersection: PackedByteArray = PackedByteArray()` *(since 4.7)*: The SPIR-V bytecode for the intersection shader stage.
- `bytecode_miss: PackedByteArray = PackedByteArray()` *(since 4.7)*: The SPIR-V bytecode for the miss shader stage.
- `bytecode_raygen: PackedByteArray = PackedByteArray()` *(since 4.7)*: The SPIR-V bytecode for the ray generation shader stage.
- `bytecode_tesselation_control: PackedByteArray = PackedByteArray()`: The SPIR-V bytecode for the tessellation control shader stage.
- `bytecode_tesselation_evaluation: PackedByteArray = PackedByteArray()`: The SPIR-V bytecode for the tessellation evaluation shader stage.
- `bytecode_vertex: PackedByteArray = PackedByteArray()`: The SPIR-V bytecode for the vertex shader stage.
- `compile_error_any_hit: String = ""` *(since 4.7)*: The compilation error message for the any hit shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_closest_hit: String = ""` *(since 4.7)*: The compilation error message for the closest hit shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_compute: String = ""`: The compilation error message for the compute shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_fragment: String = ""`: The compilation error message for the fragment shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_intersection: String = ""` *(since 4.7)*: The compilation error message for the intersection shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_miss: String = ""` *(since 4.7)*: The compilation error message for the miss shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_raygen: String = ""` *(since 4.7)*: The compilation error message for the ray generation shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_tesselation_control: String = ""`: The compilation error message for the tessellation control shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_tesselation_evaluation: String = ""`: The compilation error message for the tessellation evaluation shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.
- `compile_error_vertex: String = ""`: The compilation error message for the vertex shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.

## Methods

- `get_stage_bytecode(stage: int) -> PackedByteArray const`: Equivalent to getting one of `bytecode_compute`, `bytecode_fragment`, `bytecode_tesselation_control`, `bytecode_tesselation_evaluation`, `bytecode_vertex`.
- `get_stage_compile_error(stage: int) -> String const`: Returns the compilation error message for the given shader `stage`. Equivalent to getting one of `compile_error_compute`, `compile_error_fragment`, `compile_error_tesselation_control`, `compile_error_tesselation_evaluation`, `compile_error_vertex`.
- `set_stage_bytecode(stage: int, bytecode: PackedByteArray) -> void`: Sets the SPIR-V `bytecode` for the given shader `stage`. Equivalent to setting one of `bytecode_compute`, `bytecode_fragment`, `bytecode_tesselation_control`, `bytecode_tesselation_evaluation`, `bytecode_vertex`.
- `set_stage_compile_error(stage: int, compile_error: String) -> void`: Sets the compilation error message for the given shader `stage` to `compile_error`. Equivalent to setting one of `compile_error_compute`, `compile_error_fragment`, `compile_error_tesselation_control`, `compile_error_tesselation_evaluation`, `compile_error_vertex`.

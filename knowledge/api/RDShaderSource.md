# RDShaderSource (Godot 4.8)

Inherits: `RefCounted`

Shader source code (used by `RenderingDevice`).

## Properties

- `language: int = 0`: The language the shader is written in.
- `source_any_hit: String = ""` *(since 4.7)*: Source code for the shader's any hit stage.
- `source_closest_hit: String = ""` *(since 4.7)*: Source code for the shader's closest hit stage.
- `source_compute: String = ""`: Source code for the shader's compute stage.
- `source_fragment: String = ""`: Source code for the shader's fragment stage.
- `source_intersection: String = ""` *(since 4.7)*: Source code for the shader's intersection stage.
- `source_miss: String = ""` *(since 4.7)*: Source code for the shader's miss stage.
- `source_raygen: String = ""` *(since 4.7)*: Source code for the shader's ray generation stage.
- `source_tesselation_control: String = ""`: Source code for the shader's tessellation control stage.
- `source_tesselation_evaluation: String = ""`: Source code for the shader's tessellation evaluation stage.
- `source_vertex: String = ""`: Source code for the shader's vertex stage.

## Methods

- `get_stage_source(stage: int) -> String const`: Returns source code for the specified shader `stage`. Equivalent to getting one of `source_compute`, `source_fragment`, `source_tesselation_control`, `source_tesselation_evaluation` or `source_vertex`.
- `set_stage_source(stage: int, source: String) -> void`: Sets `source` code for the specified shader `stage`. Equivalent to setting one of `source_compute`, `source_fragment`, `source_tesselation_control`, `source_tesselation_evaluation` or `source_vertex`.

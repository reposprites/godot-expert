# RDPipelineShader (Godot 4.8)

Inherits: `RefCounted`
New in 4.7

Pipeline shader (used by `RenderingDevice`).

## Properties

- `shader: RID = RID()`: Shader resource. The required stage is selected by the pipeline.
- `specialization_constants: RDPipelineSpecializationConstant[] = []`: Specialization constants applied to the selected shader stage at pipeline creation time.

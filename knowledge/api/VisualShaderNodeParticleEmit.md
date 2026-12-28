# VisualShaderNodeParticleEmit (Godot 4.8)

Inherits: `VisualShaderNode`

A visual shader node that forces to emit a particle from a sub-emitter.

## Properties

- `flags: int = 31`: Flags used to override the properties defined in the sub-emitter's process material.

## Constants

- `EMIT_FLAG_POSITION = 1 [EmitFlags]`: If enabled, the particle starts with the position defined by this node.
- `EMIT_FLAG_ROT_SCALE = 2 [EmitFlags]`: If enabled, the particle starts with the rotation and scale defined by this node.
- `EMIT_FLAG_VELOCITY = 4 [EmitFlags]`: If enabled,the particle starts with the velocity defined by this node.
- `EMIT_FLAG_COLOR = 8 [EmitFlags]`: If enabled, the particle starts with the color defined by this node.
- `EMIT_FLAG_CUSTOM = 16 [EmitFlags]`: If enabled, the particle starts with the `CUSTOM` data defined by this node.

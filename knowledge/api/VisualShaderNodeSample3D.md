# VisualShaderNodeSample3D (Godot 4.8)

Inherits: `VisualShaderNode`

A base node for nodes which samples 3D textures in the visual shader graph.

## Properties

- `source: int = 0`: An input source type.

## Constants

- `SOURCE_TEXTURE = 0 [Source]`: Creates internal uniform and provides a way to assign it within node.
- `SOURCE_PORT = 1 [Source]`: Use the uniform texture from sampler port.
- `SOURCE_MAX = 2 [Source]`: Represents the size of the `Source` enum.

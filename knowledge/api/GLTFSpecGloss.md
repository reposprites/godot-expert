# GLTFSpecGloss (Godot 4.8)

Inherits: `Resource`

Archived glTF extension for specular/glossy materials.

## Properties

- `diffuse_factor: Color = Color(1, 1, 1, 1)`: The reflected diffuse factor of the material.
- `diffuse_img: Image`: The diffuse texture.
- `gloss_factor: float = 1.0`: The glossiness or smoothness of the material.
- `spec_gloss_img: Image`: The specular-glossiness texture.
- `specular_factor: Color = Color(1, 1, 1, 1)`: The specular RGB color of the material. The alpha channel is unused.

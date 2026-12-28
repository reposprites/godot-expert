# GPUParticlesCollisionSDF3D (Godot 4.8)

Inherits: `GPUParticlesCollision3D`

A baked signed distance field 3D particle collision shape affecting `GPUParticles3D` nodes.

## Properties

- `bake_mask: int = 4294967295`: The visual layers to account for when baking the particle collision SDF. Only `MeshInstance3D`s whose `VisualInstance3D.layers` match with this `bake_mask` will be included in the generated particle collision SDF. By default, all objects are taken into account for the particle collision SDF baking.
- `resolution: int = 2`: The bake resolution to use for the signed distance field `texture`. The texture must be baked again for changes to the `resolution` property to be effective. Higher resolutions have a greater performance cost and take more time to bake. Higher resolutions also result in larger baked textures, leading to increased VRAM and storage space requirements. To improve performance and reduce bake times, use the lowest resolution possible for the object you're representing the collision of.
- `size: Vector3 = Vector3(2, 2, 2)`: The collision SDF's size in 3D units. To improve SDF quality, the `size` should be set as small as possible while covering the parts of the scene you need.
- `texture: Texture3D`: The 3D texture representing the signed distance field.
- `thickness: float = 1.0`: The collision shape's thickness. Unlike other particle colliders, `GPUParticlesCollisionSDF3D` is actually hollow on the inside. `thickness` can be increased to prevent particles from tunneling through the collision shape at high speeds, or when the `GPUParticlesCollisionSDF3D` is moved.

## Methods

- `get_bake_mask_value(layer_number: int) -> bool const`: Returns whether or not the specified layer of the `bake_mask` is enabled, given a `layer_number` between 1 and 32.
- `set_bake_mask_value(layer_number: int, value: bool) -> void`: Based on `value`, enables or disables the specified layer in the `bake_mask`, given a `layer_number` between 1 and 32.

## Constants

- `RESOLUTION_16 = 0 [Resolution]`: Bake a 16×16×16 signed distance field. This is the fastest option, but also the least precise.
- `RESOLUTION_32 = 1 [Resolution]`: Bake a 32×32×32 signed distance field.
- `RESOLUTION_64 = 2 [Resolution]`: Bake a 64×64×64 signed distance field.
- `RESOLUTION_128 = 3 [Resolution]`: Bake a 128×128×128 signed distance field.
- `RESOLUTION_256 = 4 [Resolution]`: Bake a 256×256×256 signed distance field.
- `RESOLUTION_512 = 5 [Resolution]`: Bake a 512×512×512 signed distance field. This is the slowest option, but also the most precise.
- `RESOLUTION_MAX = 6 [Resolution]`: Represents the size of the `Resolution` enum.

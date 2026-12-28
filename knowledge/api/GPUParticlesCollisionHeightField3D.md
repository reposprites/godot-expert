# GPUParticlesCollisionHeightField3D (Godot 4.8)

Inherits: `GPUParticlesCollision3D`

A real-time heightmap-shaped 3D particle collision shape affecting `GPUParticles3D` nodes.

## Properties

- `follow_camera_enabled: bool = false`: If `true`, the `GPUParticlesCollisionHeightField3D` will follow the current camera in global space. The `GPUParticlesCollisionHeightField3D` does not need to be a child of the `Camera3D` node for this to work.
- `heightfield_mask: int = 1048575` *(since 4.4)*: The visual layers to account for when updating the heightmap. Only `MeshInstance3D`s whose `VisualInstance3D.layers` match with this `heightfield_mask` will be included in the heightmap collision update. By default, all 20 user-visible layers are taken into account for updating the heightmap collision.
- `resolution: int = 2`: Higher resolutions can represent small details more accurately in large scenes, at the cost of lower performance. If `update_mode` is `UPDATE_MODE_ALWAYS`, consider using the lowest resolution possible.
- `size: Vector3 = Vector3(2, 2, 2)`: The collision heightmap's size in 3D units. To improve heightmap quality, `size` should be set as small as possible while covering the parts of the scene you need.
- `update_mode: int = 0`: The update policy to use for the generated heightmap.

## Methods

- `get_heightfield_mask_value(layer_number: int) -> bool const` *(since 4.4)*: Returns `true` if the specified layer of the `heightfield_mask` is enabled, given a `layer_number` between `1` and `20`, inclusive.
- `set_heightfield_mask_value(layer_number: int, value: bool) -> void` *(since 4.4)*: Based on `value`, enables or disables the specified layer in the `heightfield_mask`, given a `layer_number` between `1` and `20`, inclusive.

## Constants

- `RESOLUTION_256 = 0 [Resolution]`: Generate a 256×256 heightmap. Intended for small-scale scenes, or larger scenes with no distant particles.
- `RESOLUTION_512 = 1 [Resolution]`: Generate a 512×512 heightmap. Intended for medium-scale scenes, or larger scenes with no distant particles.
- `RESOLUTION_1024 = 2 [Resolution]`: Generate a 1024×1024 heightmap. Intended for large scenes with distant particles.
- `RESOLUTION_2048 = 3 [Resolution]`: Generate a 2048×2048 heightmap. Intended for very large scenes with distant particles.
- `RESOLUTION_4096 = 4 [Resolution]`: Generate a 4096×4096 heightmap. Intended for huge scenes with distant particles.
- `RESOLUTION_8192 = 5 [Resolution]`: Generate a 8192×8192 heightmap. Intended for gigantic scenes with distant particles.
- `RESOLUTION_MAX = 6 [Resolution]`: Represents the size of the `Resolution` enum.
- `UPDATE_MODE_WHEN_MOVED = 0 [UpdateMode]`: Only update the heightmap when the `GPUParticlesCollisionHeightField3D` node is moved, or when the camera moves if `follow_camera_enabled` is `true`. An update can be forced by slightly moving the `GPUParticlesCollisionHeightField3D` in any direction, or by calling `RenderingServer.particles_collision_height_field_update`.
- `UPDATE_MODE_ALWAYS = 1 [UpdateMode]`: Update the heightmap every frame. This has a significant performance cost. This update should only be used when geometry that particles can collide with changes significantly during gameplay.

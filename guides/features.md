# How to build common features cheaply (and nicely)

Check the class page in `../knowledge/api/` before writing code.

## Thousands of identical objects (stones, grass, crowds, coins)
- One `MultiMeshInstance3D` per mesh and material. Set `MultiMesh.instance_count`
  once, then only change `MultiMesh.visible_instance_count`.
- A MultiMesh is culled as one object: split large worlds into chunks.
- Never keep a node per item. Simulate in arrays and write transforms in bulk
  with `MultiMesh.buffer`.
- Old phone: draw only the visible shell of a pile, not its inside.

## Many moving actors (enemies, helpers)
- Up to about 100: ordinary nodes. Beyond that: arrays plus MultiMesh, or
  `PhysicsServer3D` directly.
- Distance checks in one manager loop beat hundreds of monitoring `Area3D` nodes.
- Pool projectiles and effects instead of `instantiate()` and `queue_free()` per shot.

## Lighting
- Cheapest good look: one `DirectionalLight3D`, ambient light from the sky, AO
  baked into textures.
- Static scenes on phones: `LightmapGI`, set extra lights' `Light3D.light_bake_mode` to static.
- Use `Light3D.distance_fade_enabled` for omni and spot lights.

## Particles and trails
- Old phone: `CPUParticles3D` with low `CPUParticles3D.amount`. Otherwise `GPUParticles3D`
  with a tight `GPUParticles3D.visibility_aabb`.
- Scale by tier with `GPUParticles3D.amount_ratio` (no restart).
- Trails: `Trail3D` exists from Godot 4.8 on. Built-in GPU particle trails do not
  work in Compatibility.

## Level of detail
- Imported meshes get automatic LOD. Tune with `Viewport.mesh_lod_threshold`.
- Hide small things far away with `GeometryInstance3D.visibility_range_end`.
- Indoor or blocked sight lines: `rendering/occlusion_culling/use_occlusion_culling`
  plus `OccluderInstance3D`.

## Materials and shaders
- Reuse materials and shaders. Prefer opaque, then alpha scissor, then blend.
- Phones: `BaseMaterial3D.SHADING_MODE_PER_VERTEX` for background objects,
  few texture reads, no screen texture effects on old phones.
- Guard `pow()` with `max(x, 0.0)`: a negative base is undefined and mobile GPUs
  can turn it into black or flickering pixels.

## Loading without hitches
- `ResourceLoader.load_threaded_request` for levels.
- Show each material once behind the loading screen if a first-use stutter remains
  (see `../knowledge/docs/tutorials/performance/pipeline_compilations.rst`).

## Touch controls
- From 4.7 on use the built-in `VirtualJoystick` node instead of a custom joystick.

## 2D games
- Compatibility renderer on every tier is usually enough.
- Use `TileMapLayer`, never the deprecated `TileMap`.
- Atlases keep batching intact.

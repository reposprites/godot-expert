# GPUParticles2D (Godot 4.8)

Inherits: `Node2D`

A 2D particle emitter.

## Properties

- `amount: int = 8`: The number of particles to emit in one emission cycle. The effective emission rate is `(amount * amount_ratio) / lifetime` particles per second. Higher values will increase GPU requirements, even if not all particles are visible at a given time or if `amount_ratio` is decreased.
- `amount_ratio: float = 1.0` *(since 4.2)*: The ratio of particles that should actually be emitted. If set to a value lower than `1.0`, this will set the amount of emitted particles throughout the lifetime to `amount * amount_ratio`. Unlike changing `amount`, changing `amount_ratio` while emitting does not affect already-emitted particles and doesn't cause the particle system to restart. `amount_ratio` can be used to create effects that make the number of emitted particles vary over time.
- `collision_base_size: float = 1.0`: Multiplier for particle's collision radius. `1.0` corresponds to the size of the sprite. If particles appear to sink into the ground when colliding, increase this value. If particles appear to float when colliding, decrease this value. Only effective if `ParticleProcessMaterial.collision_mode` is `ParticleProcessMaterial.COLLISION_RIGID` or `ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT`.
- `draw_order: int = 1`: Particle draw order.
- `emitting: bool = true`: If `true`, particles are being emitted. `emitting` can be used to start and stop particles from emitting. However, if `one_shot` is `true` setting `emitting` to `true` will not restart the emission cycle unless all active particles have finished processing. Use the `finished` signal to be notified once all active particles finish processing.
- `explosiveness: float = 0.0`: How rapidly particles in an emission cycle are emitted. If greater than `0`, there will be a gap in emissions before the next cycle begins.
- `fixed_fps: int = 30`: The particle system's frame rate is fixed to a value. For example, changing the value to 2 will make the particles render at 2 frames per second. Note this does not slow down the simulation of the particle system itself.
- `fract_delta: bool = true`: If `true`, results in fractional delta calculation which has a smoother particles display effect.
- `interp_to_end: float = 0.0` *(since 4.2)*: Causes all the particles in this node to interpolate towards the end of their lifetime.
- `interpolate: bool = true`: Enables particle interpolation, which makes the particle movement smoother when their `fixed_fps` is lower than the screen refresh rate.
- `lifetime: float = 1.0`: The amount of time each particle will exist (in seconds). The effective emission rate is `(amount * amount_ratio) / lifetime` particles per second.
- `local_coords: bool = false`: If `true`, particles use the parent node's coordinate space (known as local coordinates). This will cause particles to move and rotate along the `GPUParticles2D` node (and its parents) when it is moved or rotated. If `false`, particles use global coordinates; they will not move or rotate along the `GPUParticles2D` node (and its parents) when it is moved or rotated.
- `one_shot: bool = false`: If `true`, only one emission cycle occurs. If set `true` during a cycle, emission will stop at the cycle's end.
- `preprocess: float = 0.0`: Particle system starts as if it had already run for this many seconds.
- `process_material: Material`: `Material` for processing particles. Can be a `ParticleProcessMaterial` or a `ShaderMaterial`.
- `randomness: float = 0.0`: Emission lifetime randomness ratio.
- `seed: int = 0` *(since 4.4)*: Sets the random seed used by the particle system. Only effective if `use_fixed_seed` is `true`.
- `speed_scale: float = 1.0`: Particle system's running speed scaling ratio. A value of `0` can be used to pause the particles.
- `sub_emitter: NodePath = NodePath("")`: Path to another `GPUParticles2D` node that will be used as a subemitter (see `ParticleProcessMaterial.sub_emitter_mode`). Subemitters can be used to achieve effects such as fireworks, sparks on collision, bubbles popping into water drops, and more.
- `texture: Texture2D`: Particle texture. If `null`, particles will be squares with a size of 1×1 pixels.
- `trail_enabled: bool = false`: If `true`, enables particle trails using a mesh skinning system.
- `trail_lifetime: float = 0.3`: The amount of time the particle's trail should represent (in seconds). Only effective if `trail_enabled` is `true`.
- `trail_section_subdivisions: int = 4`: The number of subdivisions to use for the particle trail rendering. Higher values can result in smoother trail curves, at the cost of performance due to increased mesh complexity. See also `trail_sections`. Only effective if `trail_enabled` is `true`.
- `trail_sections: int = 8`: The number of sections to use for the particle trail rendering. Higher values can result in smoother trail curves, at the cost of performance due to increased mesh complexity. See also `trail_section_subdivisions`. Only effective if `trail_enabled` is `true`.
- `use_fixed_seed: bool = false` *(since 4.4)*: If `true`, particles will use the same seed for every simulation using the seed defined in `seed`. This is useful for situations where the visual outcome should be consistent across replays, for example when using Movie Maker mode.
- `visibility_rect: Rect2 = Rect2(-100, -100, 200, 200)`: The `Rect2` that determines the node's region which needs to be visible on screen for the particle system to be active.

## Methods

- `capture_rect() -> Rect2 const`: Returns a rectangle containing the positions of all existing particles.
- `convert_from_particles(particles: Node) -> void` *(since 4.2)*: Sets this node's properties to match a given `CPUParticles2D` node.
- `emit_particle(xform: Transform2D, velocity: Vector2, color: Color, custom: Color, flags: int) -> void`: Emits a single particle. Whether `xform`, `velocity`, `color` and `custom` are applied depends on the value of `flags`. See `EmitFlags`.
- `request_particles_process(process_time: float, process_time_residual: float = 0) -> void` *(since 4.4)*: Requests the particles to process for extra process time during a single frame.
- `restart(keep_seed: bool = false) -> void`: Restarts the particle emission cycle, clearing existing particles. To avoid particles vanishing from the viewport, wait for the `finished` signal before calling.

## Signals

- `finished()` *(since 4.2)*: Emitted when all active particles have finished processing. To immediately restart the emission cycle, call `restart`.

## Constants

- `DRAW_ORDER_INDEX = 0 [DrawOrder]`: Particles are drawn in the order emitted.
- `DRAW_ORDER_LIFETIME = 1 [DrawOrder]`: Particles are drawn in order of remaining lifetime. In other words, the particle with the highest lifetime is drawn at the front.
- `DRAW_ORDER_REVERSE_LIFETIME = 2 [DrawOrder]`: Particles are drawn in reverse order of remaining lifetime. In other words, the particle with the lowest lifetime is drawn at the front.
- `EMIT_FLAG_POSITION = 1 [EmitFlags]`: Particle starts at the specified position.
- `EMIT_FLAG_ROTATION_SCALE = 2 [EmitFlags]`: Particle starts with specified rotation and scale.
- `EMIT_FLAG_VELOCITY = 4 [EmitFlags]`: Particle starts with the specified velocity vector, which defines the emission direction and speed.
- `EMIT_FLAG_COLOR = 8 [EmitFlags]`: Particle starts with specified color.
- `EMIT_FLAG_CUSTOM = 16 [EmitFlags]`: Particle starts with specified `CUSTOM` data.

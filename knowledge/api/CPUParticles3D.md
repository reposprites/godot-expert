# CPUParticles3D (Godot 4.8)

Inherits: `GeometryInstance3D`

A CPU-based 3D particle emitter.

## Properties

- `amount: int = 8`: Number of particles emitted in one emission cycle.
- `angle_curve: Curve`: Each particle's rotation will be animated along this `Curve`. Should be a unit `Curve`.
- `angle_max: float = 0.0`: Maximum angle.
- `angle_min: float = 0.0`: Minimum angle.
- `angular_velocity_curve: Curve`: Each particle's angular velocity (rotation speed) will vary along this `Curve` over its lifetime. Should be a unit `Curve`.
- `angular_velocity_max: float = 0.0`: Maximum initial angular velocity (rotation speed) applied to each particle in `degrees` per second.
- `angular_velocity_min: float = 0.0`: Minimum initial angular velocity (rotation speed) applied to each particle in `degrees` per second.
- `anim_offset_curve: Curve`: Each particle's animation offset will vary along this `Curve`. Should be a unit `Curve`.
- `anim_offset_max: float = 0.0`: Maximum animation offset.
- `anim_offset_min: float = 0.0`: Minimum animation offset.
- `anim_speed_curve: Curve`: Each particle's animation speed will vary along this `Curve`. Should be a unit `Curve`.
- `anim_speed_max: float = 0.0`: Maximum particle animation speed.
- `anim_speed_min: float = 0.0`: Minimum particle animation speed.
- `color: Color = Color(1, 1, 1, 1)`: Each particle's initial color.
- `color_initial_ramp: Gradient`: Each particle's initial color will vary along this `Gradient` (multiplied with `color`).
- `color_ramp: Gradient`: Each particle's color will vary along this `Gradient` over its lifetime (multiplied with `color`).
- `damping_curve: Curve`: Damping will vary along this `Curve`. Should be a unit `Curve`.
- `damping_max: float = 0.0`: Maximum damping.
- `damping_min: float = 0.0`: Minimum damping.
- `direction: Vector3 = Vector3(1, 0, 0)`: Unit vector specifying the particles' emission direction.
- `draw_order: int = 0`: Particle draw order.
- `emission_box_extents: Vector3`: The rectangle's extents if `emission_shape` is set to `EMISSION_SHAPE_BOX`.
- `emission_colors: PackedColorArray = PackedColorArray()`: Sets the `Color`s to modulate particles by when using `EMISSION_SHAPE_POINTS` or `EMISSION_SHAPE_DIRECTED_POINTS`.
- `emission_normals: PackedVector3Array`: Sets the direction the particles will be emitted in when using `EMISSION_SHAPE_DIRECTED_POINTS`.
- `emission_points: PackedVector3Array`: Sets the initial positions to spawn particles when using `EMISSION_SHAPE_POINTS` or `EMISSION_SHAPE_DIRECTED_POINTS`.
- `emission_ring_axis: Vector3`: The axis of the ring when using the emitter `EMISSION_SHAPE_RING`.
- `emission_ring_cone_angle: float` *(since 4.4)*: The angle of the cone when using the emitter `EMISSION_SHAPE_RING`. The default angle of 90 degrees results in a ring, while an angle of 0 degrees results in a cone. Intermediate values will result in a ring where one end is larger than the other.
- `emission_ring_height: float`: The height of the ring when using the emitter `EMISSION_SHAPE_RING`.
- `emission_ring_inner_radius: float`: The inner radius of the ring when using the emitter `EMISSION_SHAPE_RING`.
- `emission_ring_radius: float`: The radius of the ring when using the emitter `EMISSION_SHAPE_RING`.
- `emission_shape: int = 0`: Particles will be emitted inside this region.
- `emission_sphere_radius: float`: The sphere's radius if `EmissionShape` is set to `EMISSION_SHAPE_SPHERE`.
- `emitting: bool = true`: If `true`, particles are being emitted. `emitting` can be used to start and stop particles from emitting. However, if `one_shot` is `true` setting `emitting` to `true` will not restart the emission cycle until after all active particles finish processing. You can use the `finished` signal to be notified once all active particles finish processing.
- `explosiveness: float = 0.0`: How rapidly particles in an emission cycle are emitted. If greater than `0`, there will be a gap in emissions before the next cycle begins.
- `fixed_fps: int = 0`: The particle system's frame rate is fixed to a value. For example, changing the value to 2 will make the particles render at 2 frames per second. Note this does not slow down the particle system itself.
- `flatness: float = 0.0`: Amount of `spread` in Y/Z plane. A value of `1` restricts particles to X/Z plane.
- `fract_delta: bool = true`: If `true`, results in fractional delta calculation which has a smoother particles display effect.
- `gravity: Vector3 = Vector3(0, -9.8, 0)`: Gravity applied to every particle.
- `hue_variation_curve: Curve`: Each particle's hue will vary along this `Curve`. Should be a unit `Curve`.
- `hue_variation_max: float = 0.0`: Maximum hue variation.
- `hue_variation_min: float = 0.0`: Minimum hue variation.
- `initial_velocity_max: float = 0.0`: Maximum value of the initial velocity.
- `initial_velocity_min: float = 0.0`: Minimum value of the initial velocity.
- `lifetime: float = 1.0`: Amount of time each particle will exist.
- `lifetime_randomness: float = 0.0`: Particle lifetime randomness ratio.
- `linear_accel_curve: Curve`: Each particle's linear acceleration will vary along this `Curve`. Should be a unit `Curve`.
- `linear_accel_max: float = 0.0`: Maximum linear acceleration.
- `linear_accel_min: float = 0.0`: Minimum linear acceleration.
- `local_coords: bool = false`: If `true`, particles use the parent node's coordinate space (known as local coordinates). This will cause particles to move and rotate along the `CPUParticles3D` node (and its parents) when it is moved or rotated. If `false`, particles use global coordinates; they will not move or rotate along the `CPUParticles3D` node (and its parents) when it is moved or rotated.
- `mesh: Mesh`: The `Mesh` used for each particle. If `null`, particles will be spheres.
- `one_shot: bool = false`: If `true`, only one emission cycle occurs. If set `true` during a cycle, emission will stop at the cycle's end.
- `orbit_velocity_curve: Curve`: Each particle's orbital velocity will vary along this `Curve`. Should be a unit `Curve`.
- `orbit_velocity_max: float`: Maximum orbit velocity.
- `orbit_velocity_min: float`: Minimum orbit velocity.
- `particle_flag_align_y: bool = false`: Align Y axis of particle with the direction of its velocity.
- `particle_flag_disable_z: bool = false`: If `true`, particles will not move on the Z axis.
- `particle_flag_rotate_y: bool = false`: If `true`, particles rotate around Y axis by `angle_min`.
- `preprocess: float = 0.0`: Particle system starts as if it had already run for this many seconds.
- `radial_accel_curve: Curve`: Each particle's radial acceleration will vary along this `Curve`. Should be a unit `Curve`.
- `radial_accel_max: float = 0.0`: Maximum radial acceleration.
- `radial_accel_min: float = 0.0`: Minimum radial acceleration.
- `randomness: float = 0.0`: Emission lifetime randomness ratio.
- `scale_amount_curve: Curve`: Each particle's scale will vary along this `Curve`. Should be a unit `Curve`.
- `scale_amount_max: float = 1.0`: Maximum scale.
- `scale_amount_min: float = 1.0`: Minimum scale.
- `scale_curve_x: Curve`: Curve for the scale over life, along the x axis.
- `scale_curve_y: Curve`: Curve for the scale over life, along the y axis.
- `scale_curve_z: Curve`: Curve for the scale over life, along the z axis.
- `seed: int = 0` *(since 4.4)*: Sets the random seed used by the particle system. Only effective if `use_fixed_seed` is `true`.
- `speed_scale: float = 1.0`: Particle system's running speed scaling ratio. A value of `0` can be used to pause the particles.
- `split_scale: bool = false`: If set to `true`, three different scale curves can be specified, one per scale axis.
- `spread: float = 45.0`: Each particle's initial direction range from `+spread` to `-spread` degrees. Applied to X/Z plane and Y/Z planes.
- `tangential_accel_curve: Curve`: Each particle's tangential acceleration will vary along this `Curve`. Should be a unit `Curve`.
- `tangential_accel_max: float = 0.0`: Maximum tangent acceleration.
- `tangential_accel_min: float = 0.0`: Minimum tangent acceleration.
- `use_fixed_seed: bool = false` *(since 4.4)*: If `true`, particles will use the same seed for every simulation using the seed defined in `seed`. This is useful for situations where the visual outcome should be consistent across replays, for example when using Movie Maker mode.
- `visibility_aabb: AABB = AABB(0, 0, 0, 0, 0, 0)` *(since 4.3)*: The `AABB` that determines the node's region which needs to be visible on screen for the particle system to be active.

## Methods

- `capture_aabb() -> AABB const` *(since 4.4)*: Returns the axis-aligned bounding box that contains all the particles that are active in the current frame.
- `convert_from_particles(particles: Node) -> void`: Sets this node's properties to match a given `GPUParticles3D` node with an assigned `ParticleProcessMaterial`.
- `get_param_curve(param: int) -> Curve const`: Returns the `Curve` of the parameter specified by `Parameter`.
- `get_param_max(param: int) -> float const`: Returns the maximum value range for the given parameter.
- `get_param_min(param: int) -> float const`: Returns the minimum value range for the given parameter.
- `get_particle_flag(particle_flag: int) -> bool const`: Returns the enabled state of the given particle flag.
- `request_particles_process(process_time: float, process_time_residual: float = 0.0) -> void` *(since 4.4)*: Requests the particles to process for extra process time during a single frame.
- `restart(keep_seed: bool = false) -> void`: Restarts the particle emitter.
- `set_param_curve(param: int, curve: Curve) -> void`: Sets the `Curve` of the parameter specified by `Parameter`. Should be a unit `Curve`.
- `set_param_max(param: int, value: float) -> void`: Sets the maximum value for the given parameter.
- `set_param_min(param: int, value: float) -> void`: Sets the minimum value for the given parameter.
- `set_particle_flag(particle_flag: int, enable: bool) -> void`: Enables or disables the given particle flag.

## Signals

- `finished()` *(since 4.2)*: Emitted when all active particles have finished processing. When `one_shot` is disabled, particles will process continuously, so this is never emitted.

## Constants

- `DRAW_ORDER_INDEX = 0 [DrawOrder]`: Particles are drawn in the order emitted.
- `DRAW_ORDER_LIFETIME = 1 [DrawOrder]`: Particles are drawn in order of remaining lifetime. In other words, the particle with the highest lifetime is drawn at the front.
- `DRAW_ORDER_VIEW_DEPTH = 2 [DrawOrder]`: Particles are drawn in order of depth.
- `PARAM_INITIAL_LINEAR_VELOCITY = 0 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set initial velocity properties.
- `PARAM_ANGULAR_VELOCITY = 1 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set angular velocity properties.
- `PARAM_ORBIT_VELOCITY = 2 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set orbital velocity properties.
- `PARAM_LINEAR_ACCEL = 3 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set linear acceleration properties.
- `PARAM_RADIAL_ACCEL = 4 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set radial acceleration properties.
- `PARAM_TANGENTIAL_ACCEL = 5 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set tangential acceleration properties.
- `PARAM_DAMPING = 6 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set damping properties.
- `PARAM_ANGLE = 7 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set angle properties.
- `PARAM_SCALE = 8 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set scale properties.
- `PARAM_HUE_VARIATION = 9 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set hue variation properties.
- `PARAM_ANIM_SPEED = 10 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set animation speed properties.
- `PARAM_ANIM_OFFSET = 11 [Parameter]`: Use with `set_param_min`, `set_param_max`, and `set_param_curve` to set animation offset properties.
- `PARAM_MAX = 12 [Parameter]`: Represents the size of the `Parameter` enum.
- `PARTICLE_FLAG_ALIGN_Y_TO_VELOCITY = 0 [ParticleFlags]`: Use with `set_particle_flag` to set `particle_flag_align_y`.
- `PARTICLE_FLAG_ROTATE_Y = 1 [ParticleFlags]`: Use with `set_particle_flag` to set `particle_flag_rotate_y`.
- `PARTICLE_FLAG_DISABLE_Z = 2 [ParticleFlags]`: Use with `set_particle_flag` to set `particle_flag_disable_z`.
- `PARTICLE_FLAG_MAX = 3 [ParticleFlags]`: Represents the size of the `ParticleFlags` enum.
- `EMISSION_SHAPE_POINT = 0 [EmissionShape]`: All particles will be emitted from a single point.
- `EMISSION_SHAPE_SPHERE = 1 [EmissionShape]`: Particles will be emitted in the volume of a sphere.
- `EMISSION_SHAPE_SPHERE_SURFACE = 2 [EmissionShape]`: Particles will be emitted on the surface of a sphere.
- `EMISSION_SHAPE_BOX = 3 [EmissionShape]`: Particles will be emitted in the volume of a box.
- `EMISSION_SHAPE_POINTS = 4 [EmissionShape]`: Particles will be emitted at a position chosen randomly among `emission_points`. Particle color will be modulated by `emission_colors`.
- `EMISSION_SHAPE_DIRECTED_POINTS = 5 [EmissionShape]`: Particles will be emitted at a position chosen randomly among `emission_points`. Particle velocity and rotation will be set based on `emission_normals`. Particle color will be modulated by `emission_colors`.
- `EMISSION_SHAPE_RING = 6 [EmissionShape]`: Particles will be emitted in a ring or cylinder.
- `EMISSION_SHAPE_MAX = 7 [EmissionShape]`: Represents the size of the `EmissionShape` enum.

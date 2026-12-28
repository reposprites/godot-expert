# Area2D (Godot 4.8)

Inherits: `CollisionObject2D`

A region of 2D space that detects other `CollisionObject2D`s entering or exiting it.

## Properties

- `angular_damp: float = 1.0`: The rate at which objects stop spinning in this area. Represents the angular velocity lost per second.
- `angular_damp_space_override: int = 0`: Override mode for angular damping calculations within this area.
- `audio_bus_name: StringName = &"Master"`: The name of the area's audio bus.
- `audio_bus_override: bool = false`: If `true`, the area's audio bus overrides the default audio bus.
- `gravity: float = 980.0`: The area's gravity intensity (in pixels per second squared). This value multiplies the gravity direction. This is useful to alter the force of gravity without altering its direction.
- `gravity_direction: Vector2 = Vector2(0, 1)`: The area's gravity vector (not normalized).
- `gravity_point: bool = false`: If `true`, gravity is calculated from a point (set via `gravity_point_center`). See also `gravity_space_override`.
- `gravity_point_center: Vector2 = Vector2(0, 1)`: If gravity is a point (see `gravity_point`), this will be the point of attraction.
- `gravity_point_unit_distance: float = 0.0`: The distance at which the gravity strength is equal to `gravity`. For example, on a planet 100 pixels in radius with a surface gravity of 4.0 px/s², set the `gravity` to 4.0 and the unit distance to 100.0. The gravity will have falloff according to the inverse square law, so in the example, at 200 pixels from the center the gravity will be 1.0 px/s² (twice the distance, 1/4th the gravity), at 50 pixels it will be 16.0 px/s² (half the distance, 4× the gravity), and so on.
- `gravity_space_override: int = 0`: Override mode for gravity calculations within this area.
- `linear_damp: float = 0.1`: The rate at which objects stop moving in this area. Represents the linear velocity lost per second.
- `linear_damp_space_override: int = 0`: Override mode for linear damping calculations within this area.
- `monitorable: bool = true`: If `true`, other monitoring areas can detect this area.
- `monitoring: bool = true`: If `true`, the area detects bodies or areas entering and exiting it.
- `priority: int = 0`: The area's priority. Higher priority areas are processed first. The `World2D`'s physics is always processed last, after all areas.

## Methods

- `get_overlapping_areas() -> Area2D[] const`: Returns a list of intersecting `Area2D`s. The overlapping area's `CollisionObject2D.collision_layer` must be part of this area's `CollisionObject2D.collision_mask` in order to be detected.
- `get_overlapping_bodies() -> Node2D[] const`: Returns a list of intersecting `PhysicsBody2D`s and `TileMap`s. The overlapping body's `CollisionObject2D.collision_layer` must be part of this area's `CollisionObject2D.collision_mask` in order to be detected.
- `has_overlapping_areas() -> bool const`: Returns `true` if intersecting any `Area2D`s, otherwise returns `false`. The overlapping area's `CollisionObject2D.collision_layer` must be part of this area's `CollisionObject2D.collision_mask` in order to be detected.
- `has_overlapping_bodies() -> bool const`: Returns `true` if intersecting any `PhysicsBody2D`s or `TileMap`s, otherwise returns `false`. The overlapping body's `CollisionObject2D.collision_layer` must be part of this area's `CollisionObject2D.collision_mask` in order to be detected.
- `overlaps_area(area: Node) -> bool const`: Returns `true` if the given `Area2D` intersects or overlaps this `Area2D`, `false` otherwise.
- `overlaps_body(body: Node) -> bool const`: Returns `true` if the given physics body intersects or overlaps this `Area2D`, `false` otherwise.

## Signals

- `area_entered(area: Area2D)`: Emitted when the received `area` enters this area. Requires `monitoring` to be set to `true`.
- `area_exited(area: Area2D)`: Emitted when the received `area` exits this area. Requires `monitoring` to be set to `true`.
- `area_shape_entered(area_rid: RID, area: Area2D, area_shape_index: int, local_shape_index: int)`: Emitted when a `Shape2D` of the received `area` enters a shape of this area. Requires `monitoring` to be set to `true`.
- `area_shape_exited(area_rid: RID, area: Area2D, area_shape_index: int, local_shape_index: int)`: Emitted when a `Shape2D` of the received `area` exits a shape of this area. Requires `monitoring` to be set to `true`.
- `body_entered(body: Node2D)`: Emitted when the received `body` enters this area. `body` can be a `PhysicsBody2D` or a `TileMap`. `TileMap`s are detected if their `TileSet` has collision shapes configured. Requires `monitoring` to be set to `true`.
- `body_exited(body: Node2D)`: Emitted when the received `body` exits this area. `body` can be a `PhysicsBody2D` or a `TileMap`. `TileMap`s are detected if their `TileSet` has collision shapes configured. Requires `monitoring` to be set to `true`.
- `body_shape_entered(body_rid: RID, body: Node2D, body_shape_index: int, local_shape_index: int)`: Emitted when a `Shape2D` of the received `body` enters a shape of this area. `body` can be a `PhysicsBody2D` or a `TileMap`. `TileMap`s are detected if their `TileSet` has collision shapes configured. Requires `monitoring` to be set to `true`.
- `body_shape_exited(body_rid: RID, body: Node2D, body_shape_index: int, local_shape_index: int)`: Emitted when a `Shape2D` of the received `body` exits a shape of this area. `body` can be a `PhysicsBody2D` or a `TileMap`. `TileMap`s are detected if their `TileSet` has collision shapes configured. Requires `monitoring` to be set to `true`.

## Constants

- `SPACE_OVERRIDE_DISABLED = 0 [SpaceOverride]`: This area does not affect gravity/damping.
- `SPACE_OVERRIDE_COMBINE = 1 [SpaceOverride]`: This area adds its gravity/damping values to whatever has been calculated so far (in `priority` order).
- `SPACE_OVERRIDE_COMBINE_REPLACE = 2 [SpaceOverride]`: This area adds its gravity/damping values to whatever has been calculated so far (in `priority` order), ignoring any lower priority areas.
- `SPACE_OVERRIDE_REPLACE = 3 [SpaceOverride]`: This area replaces any gravity/damping, even the defaults, ignoring any lower priority areas.
- `SPACE_OVERRIDE_REPLACE_COMBINE = 4 [SpaceOverride]`: This area replaces any gravity/damping calculated so far (in `priority` order), but keeps calculating the rest of the areas.

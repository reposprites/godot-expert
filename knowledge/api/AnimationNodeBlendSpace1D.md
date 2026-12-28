# AnimationNodeBlendSpace1D (Godot 4.8)

Inherits: `AnimationRootNode`

A set of `AnimationRootNode`s placed on a virtual axis, crossfading between the two adjacent ones. Used by `AnimationTree`.

## Properties

- `blend_mode: int = 0`: Controls the interpolation between animations.
- `cyclic_length: float = 0.0` *(since 4.7)*: The cycle length in seconds used by `SYNC_MODE_CYCLIC_CONSTANT`. All animations are time-scaled so they complete one full cycle in this duration. Must be greater than `0` for cyclic sync to take effect.
- `max_space: float = 1.0`: The blend space's axis's upper limit for the points' position. See `add_blend_point`.
- `min_space: float = -1.0`: The blend space's axis's lower limit for the points' position. See `add_blend_point`.
- `snap: float = 0.1`: Position increment to snap to when moving a point on the axis.
- `sync: bool` **deprecated** Use `sync_mode` instead.: If `true`, sync mode is enabled (equivalent to `SYNC_MODE_INDEPENDENT`). This property is kept for backward compatibility.
- `sync_mode: int = 0` *(since 4.7)*: Controls how animations are synced when blended. See `SyncMode` for available options.
- `value_label: String = "value"`: Label of the virtual axis of the blend space.

## Methods

- `add_blend_point(node: AnimationRootNode, pos: float, at_index: int = -1, name: StringName = &"") -> void`: Adds a new point with `name` that represents a `node` on the virtual axis at a given position set by `pos`. You can insert it at a specific index using the `at_index` argument. If you use the default value for `at_index`, the point is inserted at the end of the blend points array.
- `find_blend_point_by_name(name: StringName) -> int const` *(since 4.7)*: Returns the index of the blend point with the given `name`. Returns `-1` if no blend point with that name is found.
- `get_blend_point_count() -> int const`: Returns the number of points on the blend axis.
- `get_blend_point_name(point: int) -> StringName const` *(since 4.7)*: Returns the name of the blend point at index `point`.
- `get_blend_point_node(point: int) -> AnimationRootNode const`: Returns the `AnimationNode` referenced by the point at index `point`.
- `get_blend_point_position(point: int) -> float const`: Returns the position of the point at index `point`.
- `remove_blend_point(point: int) -> void`: Removes the point at index `point` from the blend axis.
- `reorder_blend_point(from_index: int, to_index: int) -> void` *(since 4.7)*: Swaps the blend points at indices `from_index` and `to_index`, exchanging their positions and properties.
- `set_blend_point_name(point: int, name: StringName) -> void` *(since 4.7)*: Sets the name of the blend point at index `point`. If the name conflicts with an existing point, a unique name will be generated automatically.
- `set_blend_point_node(point: int, node: AnimationRootNode) -> void`: Changes the `AnimationNode` referenced by the point at index `point`.
- `set_blend_point_position(point: int, pos: float) -> void`: Updates the position of the point at index `point` on the blend axis.

## Constants

- `BLEND_MODE_INTERPOLATED = 0 [BlendMode]`: The interpolation between animations is linear.
- `BLEND_MODE_DISCRETE = 1 [BlendMode]`: The blend space plays the animation of the animation node which blending position is closest to. Useful for frame-by-frame 2D animations.
- `BLEND_MODE_DISCRETE_CARRY = 2 [BlendMode]`: Similar to `BLEND_MODE_DISCRETE`, but starts the new animation at the last animation's playback position.
- `SYNC_MODE_NONE = 0 [SyncMode]` *(since 4.7)*: Inactive animations are frozen and do not advance.
- `SYNC_MODE_INDEPENDENT = 1 [SyncMode]` *(since 4.7)*: Inactive animations advance with a weight of `0`. This is equivalent to the previous `sync = true` behavior.
- `SYNC_MODE_CYCLIC_MUTABLE = 2 [SyncMode]` *(since 4.7)*: All animations are time-scaled so they stay in sync, with the cycle length dynamically computed from active blend weights. This is self-normalizing: a solo animation plays at normal speed.
- `SYNC_MODE_CYCLIC_CONSTANT = 3 [SyncMode]` *(since 4.7)*: All animations are time-scaled so they complete one cycle in `cyclic_length` seconds, keeping them in sync regardless of their individual lengths.

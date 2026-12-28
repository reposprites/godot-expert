# AnimationNode (Godot 4.8)

Inherits: `Resource`

Base class for `AnimationTree` nodes. Not related to scene nodes.

## Properties

- `filter_enabled: bool`: If `true`, filtering is enabled.

## Methods

- `_get_caption() -> String virtual const`: When inheriting from `AnimationRootNode`, implement this virtual method to override the text caption for this animation node.
- `_get_child_by_name(name: StringName) -> AnimationNode virtual const`: When inheriting from `AnimationRootNode`, implement this virtual method to return a child animation node by its `name`.
- `_get_child_nodes() -> Dictionary virtual const`: When inheriting from `AnimationRootNode`, implement this virtual method to return all child animation nodes in order as a `name: node` dictionary.
- `_get_parameter_default_value(parameter: StringName) -> Variant virtual const`: When inheriting from `AnimationRootNode`, implement this virtual method to return the default value of a `parameter`. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees.
- `_get_parameter_list() -> Array virtual const`: When inheriting from `AnimationRootNode`, implement this virtual method to return a list of the properties on this animation node. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees. Format is similar to `Object.get_property_list`.
- `_has_filter() -> bool virtual const`: When inheriting from `AnimationRootNode`, implement this virtual method to return whether the blend tree editor should display filter editing on this animation node.
- `_is_parameter_read_only(parameter: StringName) -> bool virtual const`: When inheriting from `AnimationRootNode`, implement this virtual method to return whether the `parameter` is read-only. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees.
- `_process(time: float, seek: bool, is_external_seeking: bool, test_only: bool) -> float virtual` **deprecated** Currently this is mostly useless as there is a lack of many APIs to extend AnimationNode by GDScript. It is planned that a more flexible API using structures will be provided in the future.: When inheriting from `AnimationRootNode`, implement this virtual method to run some code when this animation node is processed. The `time` parameter is a relative delta, unless `seek` is `true`, in which case it is absolute.
- `add_input(name: String) -> bool`: Adds an input to the animation node. This is only useful for animation nodes created for use in an `AnimationNodeBlendTree`. If the addition fails, returns `false`.
- `blend_animation(animation: StringName, time: float, delta: float, seeked: bool, is_external_seeking: bool, blend: float, looped_flag: int = 0) -> void`: Blends an animation by `blend` amount (name must be valid in the linked `AnimationPlayer`). A `time` and `delta` may be passed, as well as whether `seeked` happened.
- `blend_input(input_index: int, time: float, seek: bool, is_external_seeking: bool, blend: float, filter: int = 0, sync: bool = true, test_only: bool = false) -> float`: Blends an input. This is only useful for animation nodes created for an `AnimationNodeBlendTree`. The `time` parameter is a relative delta, unless `seek` is `true`, in which case it is absolute. A filter mode may be optionally passed.
- `blend_node(name: StringName, node: AnimationNode, time: float, seek: bool, is_external_seeking: bool, blend: float, filter: int = 0, sync: bool = true, test_only: bool = false) -> float`: Blend another animation node (in case this animation node contains child animation nodes). This function is only useful if you inherit from `AnimationRootNode` instead, otherwise editors will not display your animation node for addition.
- `find_input(name: String) -> int const`: Returns the input index which corresponds to `name`. If not found, returns `-1`.
- `get_input_count() -> int const`: Amount of inputs in this animation node, only useful for animation nodes that go into `AnimationNodeBlendTree`.
- `get_input_name(input: int) -> String const`: Gets the name of an input by index.
- `get_parameter(name: StringName) -> Variant const`: Gets the value of a parameter. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees.
- `get_processing_animation_tree_instance_id() -> int const` *(since 4.4)*: Returns the object id of the `AnimationTree` that owns this node.
- `is_path_filtered(path: NodePath) -> bool const`: Returns `true` if the given path is filtered.
- `is_process_testing() -> bool const` *(since 4.4)*: Returns `true` if this animation node is being processed in test-only mode.
- `remove_input(index: int) -> void`: Removes an input, call this only when inactive.
- `set_filter_path(path: NodePath, enable: bool) -> void`: Adds or removes a path for the filter.
- `set_input_name(input: int, name: String) -> bool`: Sets the name of the input at the given `input` index. If the setting fails, returns `false`.
- `set_parameter(name: StringName, value: Variant) -> void`: Sets a custom parameter. These are used as local memory, because resources can be reused across the tree or scenes.

## Signals

- `animation_node_removed(object_id: int, node_name: String)`: Emitted by nodes that inherit from this class and that have an internal tree when one of their animation nodes removes. The animation nodes that emit this signal are `AnimationNodeBlendSpace1D`, `AnimationNodeBlendSpace2D`, `AnimationNodeStateMachine`, and `AnimationNodeBlendTree`.
- `animation_node_renamed(object_id: int, old_name: String, new_name: String)`: Emitted by nodes that inherit from this class and that have an internal tree when one of their animation node names changes. The animation nodes that emit this signal are `AnimationNodeBlendSpace1D`, `AnimationNodeBlendSpace2D`, `AnimationNodeStateMachine`, and `AnimationNodeBlendTree`.
- `node_updated(object_id: int)` *(since 4.7)*: Emitted by `AnimationNodeAnimation` when its `AnimationNodeAnimation.animation` resource is changed, or by `AnimationNodeBlendTree` when its connections change.
- `tree_changed()`: Emitted by nodes that inherit from this class and that have an internal tree when one of their animation nodes changes. The animation nodes that emit this signal are `AnimationNodeBlendSpace1D`, `AnimationNodeBlendSpace2D`, `AnimationNodeStateMachine`, `AnimationNodeBlendTree` and `AnimationNodeTransition`.

## Constants

- `FILTER_IGNORE = 0 [FilterAction]`: Do not use filtering.
- `FILTER_PASS = 1 [FilterAction]`: Paths matching the filter will be allowed to pass.
- `FILTER_STOP = 2 [FilterAction]`: Paths matching the filter will be discarded.
- `FILTER_BLEND = 3 [FilterAction]`: Paths matching the filter will be blended (by the blend value).

# SceneTree (Godot 4.8)

Inherits: `MainLoop`

Manages the game loop via a hierarchy of nodes.

## Properties

- `auto_accept_quit: bool = true`: If `true`, the application automatically accepts quitting requests.
- `current_scene: Node`: The root node of the currently loaded main scene, usually as a direct child of `root`. See also `change_scene_to_file`, `change_scene_to_packed`, and `reload_current_scene`.
- `debug_collisions_hint: bool = false`: If `true`, collision shapes will be visible when running the game from the editor for debugging purposes.
- `debug_navigation_hint: bool = false`: If `true`, navigation polygons will be visible when running the game from the editor for debugging purposes.
- `debug_paths_hint: bool = false`: If `true`, curves from `Path2D` and `Path3D` nodes will be visible when running the game from the editor for debugging purposes.
- `edited_scene_root: Node`: The root of the scene currently being edited in the editor. This is usually a direct child of `root`.
- `multiplayer_poll: bool = true`: If `true` (default value), enables automatic polling of the `MultiplayerAPI` for this SceneTree during `process_frame`.
- `paused: bool = false`: If `true`, the scene tree is considered paused. This causes the following behavior:
- `physics_interpolation: bool = false` *(since 4.3)*: If `true`, the renderer will interpolate the transforms of objects (both physics and non-physics) between the last two transforms, so that smooth motion is seen even when physics ticks do not coincide with rendered frames.
- `quit_on_go_back: bool = true`: If `true`, the application quits automatically when navigating back (e.g. using the system "Back" button on Android).
- `root: Window`: The tree's root `Window`. This is top-most `Node` of the scene tree, and is always present. An absolute `NodePath` always starts from this node. Children of the root node may include the loaded `current_scene`, as well as any `AutoLoad` configured in the Project Settings.

## Methods

- `call_group(group: StringName, method: StringName) -> void vararg`: Calls `method` on each node inside this tree added to the given `group`. You can pass arguments to `method` by specifying them at the end of this method call. Nodes that cannot call `method` (either because the method doesn't exist or the arguments do not match) are ignored. See also `set_group` and `notify_group`.
- `call_group_flags(flags: int, group: StringName, method: StringName) -> void vararg`: Calls the given `method` on each node inside this tree added to the given `group`. Use `flags` to customize this method's behavior (see `GroupCallFlags`). Additional arguments for `method` can be passed at the end of this method. Nodes that cannot call `method` (either because the method doesn't exist or the arguments do not match) are ignored.
- `change_scene_to_file(path: String) -> int`: Changes the running scene to the one at the given `path`, after loading it into a `PackedScene` and creating a new instance.
- `change_scene_to_node(node: Node) -> int` *(since 4.6)*: Changes the running scene to the provided `Node`. Useful when you want to set up the new scene before changing.
- `change_scene_to_packed(packed_scene: PackedScene) -> int`: Changes the running scene to a new instance of the given `PackedScene` (which must be valid).
- `create_timer(time_sec: float, process_always: bool = true, process_in_physics: bool = false, ignore_time_scale: bool = false) -> SceneTreeTimer`: Returns a new `SceneTreeTimer`. After `time_sec` in seconds have passed, the timer will emit `SceneTreeTimer.timeout` and will be automatically freed.
- `create_tween() -> Tween`: Creates and returns a new `Tween` processed in this tree. The Tween will start automatically on the next process frame or physics frame (depending on its `Tween.TweenProcessMode`).
- `get_first_node_in_group(group: StringName) -> Node`: Returns the first `Node` found inside the tree, that has been added to the given `group`, in scene hierarchy order. Returns `null` if no match is found. See also `get_nodes_in_group`.
- `get_frame() -> int const`: Returns how many physics process steps have been processed, since the application started. This is `not` a measurement of elapsed time. See also `physics_frame`. For the number of frames rendered, see `Engine.get_process_frames`.
- `get_multiplayer(for_path: NodePath = NodePath("")) -> MultiplayerAPI const`: Searches for the `MultiplayerAPI` configured for the given path, if one does not exist it searches the parent paths until one is found. If the path is empty, or none is found, the default one is returned. See `set_multiplayer`.
- `get_node_count() -> int const`: Returns the number of nodes inside this tree.
- `get_node_count_in_group(group: StringName) -> int const` *(since 4.3)*: Returns the number of nodes assigned to the given group.
- `get_nodes_in_group(group: StringName) -> Node[]`: Returns an `Array` containing all nodes inside this tree, that have been added to the given `group`, in scene hierarchy order.
- `get_processed_tweens() -> Tween[]`: Returns an `Array` of currently existing `Tween`s in the tree, including paused tweens.
- `has_group(name: StringName) -> bool const`: Returns `true` if a node added to the given group `name` exists in the tree.
- `is_accessibility_enabled() -> bool const` *(since 4.5)*: Returns `true` if accessibility features are enabled, and accessibility information updates are actively processed.
- `is_accessibility_supported() -> bool const` *(since 4.5)*: Returns `true` if accessibility features are supported by the OS and enabled in project settings.
- `notify_group(group: StringName, notification: int) -> void`: Calls `Object.notification` with the given `notification` to all nodes inside this tree added to the `group`. See also `Godot notifications` and `call_group` and `set_group`.
- `notify_group_flags(call_flags: int, group: StringName, notification: int) -> void`: Calls `Object.notification` with the given `notification` to all nodes inside this tree added to the `group`. Use `call_flags` to customize this method's behavior (see `GroupCallFlags`).
- `queue_delete(obj: Object) -> void`: Queues the given `obj` to be deleted, calling its `Object.free` at the end of the current frame. This method is similar to `Node.queue_free`.
- `quit(exit_code: int = 0) -> void`: Quits the application at the end of the current iteration, with the given `exit_code`.
- `reload_current_scene() -> int`: Reloads the currently active scene, replacing `current_scene` with a new instance of its original `PackedScene`.
- `set_group(group: StringName, property: String, value: Variant) -> void`: Sets the given `property` to `value` on all nodes inside this tree added to the given `group`. Nodes that do not have the `property` are ignored. See also `call_group` and `notify_group`.
- `set_group_flags(call_flags: int, group: StringName, property: String, value: Variant) -> void`: Sets the given `property` to `value` on all nodes inside this tree added to the given `group`. Nodes that do not have the `property` are ignored. Use `call_flags` to customize this method's behavior (see `GroupCallFlags`).
- `set_multiplayer(multiplayer: MultiplayerAPI, root_path: NodePath = NodePath("")) -> void`: Sets a custom `MultiplayerAPI` with the given `root_path` (controlling also the relative subpaths), or override the default one if `root_path` is empty.
- `unload_current_scene() -> void`: If a current scene is loaded, calling this method will unload it.

## Signals

- `node_added(node: Node)`: Emitted when the `node` enters this tree.
- `node_configuration_warning_changed(node: Node)`: Emitted when the `node`'s `Node.update_configuration_warnings` is called. Only emitted in the editor.
- `node_removed(node: Node)`: Emitted when the `node` exits this tree.
- `node_renamed(node: Node)`: Emitted when the `node`'s `Node.name` is changed.
- `physics_frame()`: Emitted immediately before `Node._physics_process` is called on every node in this tree.
- `process_frame()`: Emitted immediately before `Node._process` is called on every node in this tree.
- `scene_changed()` *(since 4.5)*: Emitted after the new scene is added to scene tree and initialized. Can be used to reliably access `current_scene` when changing scenes.
- `tree_changed()`: Emitted any time the tree's hierarchy changes (nodes being moved, renamed, etc.).
- `tree_process_mode_changed()`: Emitted when the `Node.process_mode` of any node inside the tree is changed. Only emitted in the editor, to update the visibility of disabled nodes.

## Constants

- `GROUP_CALL_DEFAULT = 0 [GroupCallFlags]`: Call nodes within a group with no special behavior (default).
- `GROUP_CALL_REVERSE = 1 [GroupCallFlags]`: Call nodes within a group in reverse tree hierarchy order (all nested children are called before their respective parent nodes).
- `GROUP_CALL_DEFERRED = 2 [GroupCallFlags]`: Call nodes within a group at the end of the current frame (can be either process or physics frame), similar to `Object.call_deferred`.
- `GROUP_CALL_UNIQUE = 4 [GroupCallFlags]`: Call nodes within a group only once, even if the call is executed many times in the same frame. Must be combined with `GROUP_CALL_DEFERRED` to work.

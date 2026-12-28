# EditorNode3DGizmo (Godot 4.8)

Inherits: `Node3DGizmo`

Gizmo for editing `Node3D` objects.

## Methods

- `_begin_handle_action(id: int, secondary: bool) -> void virtual` *(since 4.2)*
- `_commit_handle(id: int, secondary: bool, restore: Variant, cancel: bool) -> void virtual`: Override this method to commit a handle being edited (handles must have been previously added by `add_handles`). This usually means creating an `UndoRedo` action for the change, using the current handle value as "do" and the `restore` argument as "undo".
- `_commit_subgizmos(ids: PackedInt32Array, restores: Transform3D[], cancel: bool) -> void virtual`: Override this method to commit a group of subgizmos being edited (see `_subgizmos_intersect_ray` and `_subgizmos_intersect_frustum`). This usually means creating an `UndoRedo` action for the change, using the current transforms as "do" and the `restores` transforms as "undo".
- `_get_handle_name(id: int, secondary: bool) -> String virtual const`: Override this method to return the name of an edited handle (handles must have been previously added by `add_handles`). Handles can be named for reference to the user when editing.
- `_get_handle_value(id: int, secondary: bool) -> Variant virtual const`: Override this method to return the current value of a handle. This value will be requested at the start of an edit and used as the `restore` argument in `_commit_handle`.
- `_get_subgizmo_transform(id: int) -> Transform3D virtual const`: Override this method to return the current transform of a subgizmo. This transform will be requested at the start of an edit and used as the `restore` argument in `_commit_subgizmos`.
- `_is_handle_highlighted(id: int, secondary: bool) -> bool virtual const`: Override this method to return `true` whenever the given handle should be highlighted in the editor.
- `_redraw() -> void virtual`: Override this method to add all the gizmo elements whenever a gizmo update is requested. It's common to call `clear` at the beginning of this method and then add visual elements depending on the node's properties.
- `_set_handle(id: int, secondary: bool, camera: Camera3D, point: Vector2) -> void virtual`: Override this method to update the node properties when the user drags a gizmo handle (previously added with `add_handles`). The provided `point` is the mouse position in screen coordinates and the `camera` can be used to convert it to raycasts.
- `_set_subgizmo_transform(id: int, transform: Transform3D) -> void virtual`: Override this method to update the node properties during subgizmo editing (see `_subgizmos_intersect_ray` and `_subgizmos_intersect_frustum`). The `transform` is given in the `Node3D`'s local coordinate system.
- `_subgizmos_intersect_frustum(camera: Camera3D, frustum: Plane[]) -> PackedInt32Array virtual const`: Override this method to allow selecting subgizmos using mouse drag box selection. Given a `camera` and a `frustum`, this method should return which subgizmos are contained within the frustum. The `frustum` argument consists of an array with all the `Plane`s that make up the selection frustum. The returned value should contain a list of unique subgizmo identifiers, which can have any non-negative value and will be used in other virtual methods like `_get_subgizmo_transform` or `_commit_subgizmos`.
- `_subgizmos_intersect_ray(camera: Camera3D, point: Vector2) -> int virtual const`: Override this method to allow selecting subgizmos using mouse clicks. Given a `camera` and a `point` in screen coordinates, this method should return which subgizmo should be selected. The returned value should be a unique subgizmo identifier, which can have any non-negative value and will be used in other virtual methods like `_get_subgizmo_transform` or `_commit_subgizmos`.
- `add_collision_segments(segments: PackedVector3Array) -> void`: Adds the specified `segments` to the gizmo's collision shape for picking. Call this method during `_redraw`.
- `add_collision_triangles(triangles: TriangleMesh) -> void`: Adds collision triangles to the gizmo for picking. A `TriangleMesh` can be generated from a regular `Mesh` too. Call this method during `_redraw`.
- `add_handles(handles: PackedVector3Array, material: Material, ids: PackedInt32Array, billboard: bool = false, secondary: bool = false) -> void`: Adds a list of handles (points) which can be used to edit the properties of the gizmo's `Node3D`. The `ids` argument can be used to specify a custom identifier for each handle, if an empty array is passed, the ids will be assigned automatically from the `handles` argument order.
- `add_lines(lines: PackedVector3Array, material: Material, billboard: bool = false, modulate: Color = Color(1, 1, 1, 1)) -> void`: Adds lines to the gizmo (as sets of 2 points), with a given material. The lines are used for visualizing the gizmo. Call this method during `_redraw`.
- `add_mesh(mesh: Mesh, material: Material = null, transform: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0), skeleton: SkinReference = null) -> void`: Adds a mesh to the gizmo with the specified `material`, local `transform` and `skeleton`. Call this method during `_redraw`.
- `add_unscaled_billboard(material: Material, default_scale: float = 1, modulate: Color = Color(1, 1, 1, 1)) -> void`: Adds an unscaled billboard for visualization and selection. Call this method during `_redraw`.
- `clear() -> void`: Removes everything in the gizmo including meshes, collisions and handles.
- `get_node_3d() -> Node3D const`: Returns the `Node3D` node associated with this gizmo.
- `get_plugin() -> EditorNode3DGizmoPlugin const`: Returns the `EditorNode3DGizmoPlugin` that owns this gizmo. It's useful to retrieve materials using `EditorNode3DGizmoPlugin.get_material`.
- `get_subgizmo_selection() -> PackedInt32Array const`: Returns a list of the currently selected subgizmos. Can be used to highlight selected elements during `_redraw`.
- `is_selected() -> bool const` *(since 4.8)*: Returns `true` if this gizmo is currently selected. Can be used to write custom visualization logic during `_redraw`.
- `is_subgizmo_selected(id: int) -> bool const`: Returns `true` if the given subgizmo is currently selected. Can be used to highlight selected elements during `_redraw`.
- `set_hidden(hidden: bool) -> void`: Sets the gizmo's hidden state. If `true`, the gizmo will be hidden. If `false`, it will be shown.
- `set_node_3d(node: Node) -> void`: Sets the reference `Node3D` node for the gizmo. `node` must inherit from `Node3D`.

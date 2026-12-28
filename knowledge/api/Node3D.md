# Node3D (Godot 4.8)

Inherits: `Node`

Base object in 3D space, inherited by all 3D nodes.

## Properties

- `basis: Basis`: Basis of the `transform` property. Represents the rotation, scale, and shear of this node in parent space (relative to the parent node).
- `global_basis: Basis` *(since 4.2)*: Basis of the `global_transform` property. Represents the rotation, scale, and shear of this node in global space (relative to the world).
- `global_position: Vector3`: Global position (translation) of this node in global space (relative to the world). This is equivalent to the `global_transform`'s `Transform3D.origin`.
- `global_rotation: Vector3`: Global rotation of this node as `Euler angles`, in radians and in global space (relative to the world). This value is obtained from `global_basis`'s rotation.
- `global_rotation_degrees: Vector3`: The `global_rotation` of this node, in degrees instead of radians.
- `global_transform: Transform3D`: The transformation of this node, in global space (relative to the world). Contains and represents this node's `global_position`, `global_rotation`, and global scale.
- `position: Vector3 = Vector3(0, 0, 0)`: Position (translation) of this node in parent space (relative to the parent node). This is equivalent to the `transform`'s `Transform3D.origin`.
- `quaternion: Quaternion`: Rotation of this node represented as a `Quaternion` in parent space (relative to the parent node). This value is obtained from `basis`'s rotation.
- `rotation: Vector3 = Vector3(0, 0, 0)`: Rotation of this node as `Euler angles`, in radians and in parent space (relative to the parent node). This value is obtained from `basis`'s rotation.
- `rotation_degrees: Vector3`: The `rotation` of this node, in degrees instead of radians.
- `rotation_edit_mode: int = 0`: How this node's rotation and scale are displayed in the Inspector dock.
- `rotation_order: int = 2`: The axis rotation order of the `rotation` property. In Godot, Euler angles always use intrinsic order, meaning that the final orientation is calculated by rotating around the local axes in this order.
- `scale: Vector3 = Vector3(1, 1, 1)`: Scale of this node in local space (relative to this node). This value is obtained from `basis`'s scale.
- `top_level: bool = false`: If `true`, the node does not inherit its transformations from its parent. As such, node transformations will only be in global space, which also means that `global_transform` and `transform` will be identical.
- `transform: Transform3D = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`: The local transformation of this node, in parent space (relative to the parent node). Contains and represents this node's `position`, `rotation`, and `scale`.
- `visibility_parent: NodePath = NodePath("")`: Path to the visibility range parent for this node and its descendants. The visibility parent must be a `GeometryInstance3D`.
- `visible: bool = true`: If `true`, this node can be visible. The node is only rendered when all of its ancestors are visible, as well. That means `is_visible_in_tree` must return `true`.

## Methods

- `add_gizmo(gizmo: Node3DGizmo) -> void`: Attaches the given `gizmo` to this node. Only works in the editor.
- `clear_gizmos() -> void`: Clears all `EditorNode3DGizmo` objects attached to this node. Only works in the editor.
- `clear_subgizmo_selection() -> void`: Deselects all subgizmos for this node. Useful to call when the selected subgizmo may no longer exist after a property change. Only works in the editor.
- `force_update_transform() -> void`: Forces the node's `global_transform` to update, by sending `NOTIFICATION_TRANSFORM_CHANGED`. Fails if the node is not inside the tree.
- `get_gizmos() -> Node3DGizmo[] const`: Returns all the `EditorNode3DGizmo` objects attached to this node. Only works in the editor.
- `get_global_transform_interpolated() -> Transform3D` *(since 4.4)*: When using physics interpolation, there will be circumstances in which you want to know the interpolated (displayed) transform of a node rather than the standard transform (which may only be accurate to the most recent physics tick).
- `get_parent_node_3d() -> Node3D const`: Returns the parent `Node3D` that directly affects this node's `global_transform`. Returns `null` if no parent exists, the parent is not a `Node3D`, or `top_level` is `true`.
- `get_world_3d() -> World3D const`: Returns the `World3D` this node is registered to.
- `global_rotate(axis: Vector3, angle: float) -> void`: Rotates this node's `global_basis` around the global `axis` by the given `angle`, in radians. This operation is calculated in global space (relative to the world) and preserves the `global_position`.
- `global_scale(scale: Vector3) -> void`: Scales this node's `global_basis` by the given `scale` factor. This operation is calculated in global space (relative to the world) and preserves the `global_position`.
- `global_translate(offset: Vector3) -> void`: Adds the given translation `offset` to the node's `global_position` in global space (relative to the world).
- `hide() -> void`: Prevents this node from being rendered. Equivalent to setting `visible` to `false`. This is the opposite of `show`.
- `is_local_transform_notification_enabled() -> bool const`: Returns `true` if the node receives `NOTIFICATION_LOCAL_TRANSFORM_CHANGED` whenever `transform` changes. This is enabled with `set_notify_local_transform`.
- `is_scale_disabled() -> bool const`: Returns `true` if this node's `global_transform` is automatically orthonormalized. This results in this node not appearing distorted, as if its global scale were set to `Vector3.ONE` (or its negative counterpart). See also `set_disable_scale` and `orthonormalize`.
- `is_transform_notification_enabled() -> bool const`: Returns `true` if the node receives `NOTIFICATION_TRANSFORM_CHANGED` whenever `global_transform` changes. This is enabled with `set_notify_transform`.
- `is_visible_in_tree() -> bool const`: Returns `true` if this node is inside the scene tree and the `visible` property is `true` for this node and all of its `Node3D` ancestors `in sequence`. An ancestor of any other type (such as `Node` or `Node2D`) breaks the sequence. See also `Node.get_parent`.
- `look_at(target: Vector3, up: Vector3 = Vector3(0, 1, 0), use_model_front: bool = false) -> void`: Rotates the node so that the local forward axis (-Z, `Vector3.FORWARD`) points toward the `target` position. This operation is calculated in global space (relative to the world).
- `look_at_from_position(position: Vector3, target: Vector3, up: Vector3 = Vector3(0, 1, 0), use_model_front: bool = false) -> void`: Moves the node to the specified `position`, then rotates the node to point toward the `target` position, similar to `look_at`. This operation is calculated in global space (relative to the world).
- `orthonormalize() -> void`: Orthonormalizes this node's `basis`. This method sets this node's `scale` to `Vector3.ONE` (or its negative counterpart), but preserves the `position` and `rotation`. See also `Transform3D.orthonormalized`.
- `rotate(axis: Vector3, angle: float) -> void`: Rotates this node's `basis` around the `axis` by the given `angle`, in radians. This operation is calculated in parent space (relative to the parent) and preserves the `position`.
- `rotate_object_local(axis: Vector3, angle: float) -> void`: Rotates this node's `basis` around the `axis` by the given `angle`, in radians. This operation is calculated in local space (relative to this node) and preserves the `position`.
- `rotate_x(angle: float) -> void`: Rotates this node's `basis` around the X axis by the given `angle`, in radians. This operation is calculated in parent space (relative to the parent) and preserves the `position`.
- `rotate_y(angle: float) -> void`: Rotates this node's `basis` around the Y axis by the given `angle`, in radians. This operation is calculated in parent space (relative to the parent) and preserves the `position`.
- `rotate_z(angle: float) -> void`: Rotates this node's `basis` around the Z axis by the given `angle`, in radians. This operation is calculated in parent space (relative to the parent) and preserves the `position`.
- `scale_object_local(scale: Vector3) -> void`: Scales this node's `basis` by the given `scale` factor. This operation is calculated in local space (relative to this node) and preserves the `position`.
- `set_disable_scale(disable: bool) -> void`: If `true`, this node's `global_transform` is automatically orthonormalized. This results in this node not appearing distorted, as if its global scale were set to `Vector3.ONE` (or its negative counterpart). See also `is_scale_disabled` and `orthonormalize`.
- `set_identity() -> void`: Sets this node's `transform` to `Transform3D.IDENTITY`, which resets all transformations in parent space (`position`, `rotation`, and `scale`).
- `set_ignore_transform_notification(enabled: bool) -> void`: If `true`, the node will not receive `NOTIFICATION_TRANSFORM_CHANGED` or `NOTIFICATION_LOCAL_TRANSFORM_CHANGED`.
- `set_notify_local_transform(enable: bool) -> void`: If `true`, the node will receive `NOTIFICATION_LOCAL_TRANSFORM_CHANGED` whenever `transform` changes.
- `set_notify_transform(enable: bool) -> void`: If `true`, the node will receive `NOTIFICATION_TRANSFORM_CHANGED` whenever `global_transform` changes.
- `set_subgizmo_selection(gizmo: Node3DGizmo, id: int, transform: Transform3D) -> void`: Selects the `gizmo`'s subgizmo with the given `id` and sets its transform. Only works in the editor.
- `show() -> void`: Allows this node to be rendered. Equivalent to setting `visible` to `true`. This is the opposite of `hide`.
- `to_global(local_point: Vector3) -> Vector3 const`: Returns the `local_point` converted from this node's local space to global space. This is the opposite of `to_local`.
- `to_local(global_point: Vector3) -> Vector3 const`: Returns the `global_point` converted from global space to this node's local space. This is the opposite of `to_global`.
- `translate(offset: Vector3) -> void`: Adds the given translation `offset` to the node's position, in local space (relative to this node).
- `translate_object_local(offset: Vector3) -> void`: Adds the given translation `offset` to the node's position, in local space (relative to this node).
- `update_gizmos() -> void`: Updates all the `EditorNode3DGizmo` objects attached to this node. Only works in the editor.

## Signals

- `visibility_changed()`: Emitted when this node's visibility changes (see `visible` and `is_visible_in_tree`).

## Constants

- `NOTIFICATION_TRANSFORM_CHANGED = 2000`: Notification received when this node's `global_transform` changes, if `is_transform_notification_enabled` is `true`. See also `set_notify_transform`.
- `NOTIFICATION_ENTER_WORLD = 41`: Notification received when this node is registered to a new `World3D` (see `get_world_3d`).
- `NOTIFICATION_EXIT_WORLD = 42`: Notification received when this node is unregistered from the current `World3D` (see `get_world_3d`).
- `NOTIFICATION_VISIBILITY_CHANGED = 43`: Notification received when this node's visibility changes (see `visible` and `is_visible_in_tree`).
- `NOTIFICATION_LOCAL_TRANSFORM_CHANGED = 44`: Notification received when this node's `transform` changes, if `is_local_transform_notification_enabled` is `true`. This is not received when a parent `Node3D`'s `transform` changes. See also `set_notify_local_transform`.
- `ROTATION_EDIT_MODE_EULER = 0 [RotationEditMode]`: The rotation is edited using a `Vector3` in `Euler angles`. In Godot, Euler angles always use intrinsic order, meaning that rotation happens around the local axes of the object.
- `ROTATION_EDIT_MODE_QUATERNION = 1 [RotationEditMode]`: The rotation is edited using a `Quaternion`. Quaternions avoid `gimbal lock` and having to choose an order of rotation, but are less intuitive. Quaternion rotation is mostly the same as rotors in 3D geometric algebra, except that the numbers are labeled differently.
- `ROTATION_EDIT_MODE_BASIS = 2 [RotationEditMode]`: The rotation is edited using a `Basis`. In this mode, the raw `basis`'s axes can be freely modified, but the `scale` property is not available.

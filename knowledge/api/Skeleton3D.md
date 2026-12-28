# Skeleton3D (Godot 4.8)

Inherits: `Node3D`

A node containing a bone hierarchy, used to create a 3D skeletal animation.

## Properties

- `animate_physical_bones: bool = true` **deprecated** : If you follow the recommended workflow and explicitly have `PhysicalBoneSimulator3D` as a child of `Skeleton3D`, you can control whether it is affected by raycasting without running `physical_bones_start_simulation`, by its `SkeletonModifier3D.active`.
- `modifier_callback_mode_process: int = 1` *(since 4.3)*: Sets the processing timing for the Modifier.
- `motion_scale: float = 1.0`: Multiplies the 3D position track animation.
- `show_rest_only: bool = false`: If `true`, forces the bones in their default rest pose, regardless of their values. In the editor, this also prevents the bones from being edited.

## Methods

- `add_bone(name: String) -> int`: Adds a new bone with the given name. Returns the new bone's index, or `-1` if this method fails.
- `advance(delta: float) -> void` *(since 4.5)*: Manually advance the child `SkeletonModifier3D`s by the specified time (in seconds).
- `clear_bones() -> void`: Clear all the bones in this skeleton.
- `clear_bones_global_pose_override() -> void` **deprecated** : Removes the global pose override on all bones in the skeleton.
- `create_skin_from_rest_transforms() -> Skin`
- `find_bone(name: String) -> int const`: Returns the bone index that matches `name` as its name. Returns `-1` if no bone with this name exists.
- `force_update_all_bone_transforms() -> void` **deprecated** This method should only be called internally.: Force updates the bone transforms/poses for all bones in the skeleton.
- `force_update_bone_child_transform(bone_idx: int) -> void`: Force updates the bone transform for the bone at `bone_idx` and all of its children.
- `get_bone_children(bone_idx: int) -> PackedInt32Array const`: Returns an array containing the bone indexes of all the child node of the passed in bone, `bone_idx`.
- `get_bone_count() -> int const`: Returns the number of bones in the skeleton.
- `get_bone_global_pose(bone_idx: int) -> Transform3D const`: Returns the overall transform of the specified bone, with respect to the skeleton. Being relative to the skeleton frame, this is not the actual "global" transform of the bone.
- `get_bone_global_pose_no_override(bone_idx: int) -> Transform3D const` **deprecated** : Returns the overall transform of the specified bone, with respect to the skeleton, but without any global pose overrides. Being relative to the skeleton frame, this is not the actual "global" transform of the bone.
- `get_bone_global_pose_override(bone_idx: int) -> Transform3D const` **deprecated** : Returns the global pose override transform for `bone_idx`.
- `get_bone_global_rest(bone_idx: int) -> Transform3D const`: Returns the global rest transform for `bone_idx`.
- `get_bone_meta(bone_idx: int, key: StringName) -> Variant const` *(since 4.4)*: Returns the metadata with the given `key` for the bone at index `bone_idx`.
- `get_bone_meta_list(bone_idx: int) -> StringName[] const` *(since 4.4)*: Returns the list of all metadata keys for the bone at index `bone_idx`.
- `get_bone_name(bone_idx: int) -> String const`: Returns the name of the bone at index `bone_idx`.
- `get_bone_parent(bone_idx: int) -> int const`: Returns the bone index which is the parent of the bone at `bone_idx`. If -1, then bone has no parent.
- `get_bone_pose(bone_idx: int) -> Transform3D const`: Returns the pose transform of the specified bone.
- `get_bone_pose_position(bone_idx: int) -> Vector3 const`: Returns the pose position of the bone at `bone_idx`. The returned `Vector3` is in the local coordinate space of the bone's parent, or of the `Skeleton3D` node if the bone has no parent.
- `get_bone_pose_rotation(bone_idx: int) -> Quaternion const`: Returns the pose rotation of the bone at `bone_idx`. The returned `Quaternion` is local to the bone with respect to the rotation of any parent bones.
- `get_bone_pose_scale(bone_idx: int) -> Vector3 const`: Returns the pose scale of the bone at `bone_idx`.
- `get_bone_rest(bone_idx: int) -> Transform3D const`: Returns the rest transform for a bone `bone_idx`.
- `get_bone_skin_scale(bone_idx: int) -> Vector3 const` *(since 4.8)*: Returns the skin scale of the bone at `bone_idx`.
- `get_concatenated_bone_names() -> StringName const` *(since 4.3)*: Returns all bone names concatenated with commas (`,`) as a single `StringName`.
- `get_parentless_bones() -> PackedInt32Array const`: Returns an array with all of the bones that are parentless. Another way to look at this is that it returns the indexes of all the bones that are not dependent or modified by other bones in the Skeleton.
- `get_version() -> int const`: Returns the number of times the bone hierarchy has changed within this skeleton, including renames.
- `has_bone_meta(bone_idx: int, key: StringName) -> bool const` *(since 4.4)*: Returns `true` if the bone at index `bone_idx` has metadata with the given `key`.
- `is_bone_enabled(bone_idx: int) -> bool const`: Returns whether the bone pose for the bone at `bone_idx` is enabled.
- `localize_rests() -> void`: Returns all bones in the skeleton to their rest poses.
- `physical_bones_add_collision_exception(exception: RID) -> void` **deprecated** : Adds a collision exception to the physical bone.
- `physical_bones_remove_collision_exception(exception: RID) -> void` **deprecated** : Removes a collision exception to the physical bone.
- `physical_bones_start_simulation(bones: StringName[] = []) -> void` **deprecated** : Tells the `PhysicalBone3D` nodes in the Skeleton to start simulating and reacting to the physics world.
- `physical_bones_stop_simulation() -> void` **deprecated** : Tells the `PhysicalBone3D` nodes in the Skeleton to stop simulating.
- `register_skin(skin: Skin) -> SkinReference`: Binds the given Skin to the Skeleton.
- `reset_bone_pose(bone_idx: int, reset_bone_skin_scale: bool = false) -> void`: Sets the bone pose to rest for `bone_idx`.
- `reset_bone_poses(reset_bone_skin_scale: bool = false) -> void`: Sets all bone poses to rests.
- `set_bone_enabled(bone_idx: int, enabled: bool = true) -> void`: Disables the pose for the bone at `bone_idx` if `false`, enables the bone pose if `true`.
- `set_bone_global_pose(bone_idx: int, pose: Transform3D) -> void` *(since 4.3)*: Sets the global pose transform, `pose`, for the bone at `bone_idx`.
- `set_bone_global_pose_override(bone_idx: int, pose: Transform3D, amount: float, persistent: bool = false) -> void` **deprecated** : Sets the global pose transform, `pose`, for the bone at `bone_idx`.
- `set_bone_meta(bone_idx: int, key: StringName, value: Variant) -> void` *(since 4.4)*: Sets the metadata with the given `key` to `value` for the bone at index `bone_idx`.
- `set_bone_name(bone_idx: int, name: String) -> void`: Sets the bone name, `name`, for the bone at `bone_idx`.
- `set_bone_parent(bone_idx: int, parent_idx: int) -> void`: Sets the bone index `parent_idx` as the parent of the bone at `bone_idx`. If -1, then bone has no parent.
- `set_bone_pose(bone_idx: int, pose: Transform3D) -> void` *(since 4.3)*: Sets the pose transform, `pose`, for the bone at `bone_idx`.
- `set_bone_pose_position(bone_idx: int, position: Vector3) -> void`: Sets the pose position of the bone at `bone_idx` to `position`. `position` is a `Vector3` describing a position in the local coordinate space of the bone's parent, or of the `Skeleton3D` node if the bone has no parent.
- `set_bone_pose_rotation(bone_idx: int, rotation: Quaternion) -> void`: Sets the pose rotation of the bone at `bone_idx` to `rotation`. `rotation` is a `Quaternion` describing a rotation in the bone's local coordinate space with respect to the rotation of any parent bones.
- `set_bone_pose_scale(bone_idx: int, scale: Vector3) -> void`: Sets the pose scale of the bone at `bone_idx` to `scale`.
- `set_bone_rest(bone_idx: int, rest: Transform3D) -> void`: Sets the rest transform for bone `bone_idx`.
- `set_bone_skin_scale(bone_idx: int, skin_scale: Vector3) -> void` *(since 4.8)*: Sets the skin scale of the bone at `bone_idx` to `skin_scale`. This scale does not affect bone children. This is useful for modifying the visual thickness of a skin.
- `unparent_bone_and_rest(bone_idx: int) -> void`: Unparents the bone at `bone_idx` and sets its rest position to that of its parent prior to being reset.

## Signals

- `bone_enabled_changed(bone_idx: int)`: Emitted when the bone at `bone_idx` is toggled with `set_bone_enabled`. Use `is_bone_enabled` to check the new value.
- `bone_list_changed()` *(since 4.3)*: Emitted when the list of bones changes, such as when calling `add_bone`, `set_bone_parent`, `unparent_bone_and_rest`, or `clear_bones`.
- `pose_updated()`: Emitted when the pose is updated.
- `rest_updated()` *(since 4.4)*: Emitted when the rest is updated.
- `show_rest_only_changed()`: Emitted when the value of `show_rest_only` changes.
- `skeleton_updated()` *(since 4.3)*: Emitted when the final pose has been calculated will be applied to the skin in the update process.

## Constants

- `NOTIFICATION_UPDATE_SKELETON = 50`: Notification received when this skeleton's pose needs to be updated. In that case, this is called only once per frame in a deferred process.
- `MODIFIER_CALLBACK_MODE_PROCESS_PHYSICS = 0 [ModifierCallbackModeProcess]` *(since 4.3)*: Set a flag to process modification during physics frames (see `Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS`).
- `MODIFIER_CALLBACK_MODE_PROCESS_IDLE = 1 [ModifierCallbackModeProcess]` *(since 4.3)*: Set a flag to process modification during process frames (see `Node.NOTIFICATION_INTERNAL_PROCESS`).
- `MODIFIER_CALLBACK_MODE_PROCESS_MANUAL = 2 [ModifierCallbackModeProcess]` *(since 4.5)*: Do not process modification. Use `advance` to process the modification manually.

## Removed (do NOT use, old AI training data may still suggest these)

- `bone_pose_changed(bone_idx: int)` (last seen in 4.2)

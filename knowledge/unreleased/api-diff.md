# Unreleased API: Godot 4.8 -> master

**Not in any stable release. Do not use in a game yet.**

## New classes

- `OpenXRSpatialFilterArchetype`: Structure that filters on an archetype.

## Changed classes

### AudioBusLayout

- added method `generate_from_server_bus_layout() -> void`
- added method `set_server_bus_layout() -> void`

### AudioServer

- deprecated `generate_bus_layout`: Use `AudioBusLayout.generate_from_server_bus_layout` instead.
- deprecated `set_bus_layout`: Use `AudioBusLayout.set_server_bus_layout` instead.

### AudioStreamPlaybackSynchronized

- added method `get_playback(stream_index: int) -> AudioStreamPlayback`

### CharFXTransform

- added property `font_size: int = 0`
- added property `outline_size: int = 0`
- added property `shadow: bool = false`
- added property `shadow_offset: Vector2 = Vector2(0, 0)`

### ConeTwistJoint3D

- added method `get_applied_force() -> float const`
- added method `get_applied_torque() -> float const`

### DisplayServer

- added constant `SCREEN_HINGE_STATUS_CLOSED = 0 [ScreenHingeStatus]`
- added constant `SCREEN_HINGE_STATUS_FULLY_OPEN = 1 [ScreenHingeStatus]`
- added constant `SCREEN_HINGE_STATUS_PARTIALLY_OPEN = 2 [ScreenHingeStatus]`
- added constant `SCREEN_HINGE_STATUS_UNKNOWN = 3 [ScreenHingeStatus]`
- added constant `WINDOW_EVENT_HINGE_STATUS_CHANGED = 10 [WindowEvent]`
- added method `clipboard_set_image(image: Image) -> void`
- added method `screen_get_hinge_angle(screen: int = -1) -> float const`
- added method `screen_get_hinge_state(screen: int = -1) -> int const`

### EditorInterface

- added method `get_class_icon(class: String, fallback: String = "") -> Texture2D`
- added method `get_object_icon(object: Object, fallback: String = "") -> Texture2D`

### EditorResourceConversionPlugin

- added method `_replaces_source() -> bool virtual const`

### EditorSettings

- added property `text_editor/completion/code_complete_on_period: bool`
- added property `text_editor/theme/highlighting/unnecessary_code_opacity: float`
- removed property `filesystem/directories/default_project_path: String`

### FontFile

- added property `use_missing_glyph: bool = false`

### Generic6DOFJoint3D

- added method `get_applied_force() -> float const`
- added method `get_applied_torque() -> float const`

### HingeJoint3D

- added method `get_applied_force() -> float const`
- added method `get_applied_torque() -> float const`

### OpenXRSpatialComponentPlaneSemanticLabelList

- added constant `PLANE_SEMANTIC_LABEL_DOOR = 6 [PlaneSemanticLabel]`
- added constant `PLANE_SEMANTIC_LABEL_WINDOW = 7 [PlaneSemanticLabel]`

### OpenXRSpatialEntityExtension

- added method `get_snapshot_archetypes(spatial_snapshot: RID) -> Dictionary[int, Array]`
- added method `supports_archetypes() -> bool const`

### OpenXRStructureBase

- added method `has_structure_type(structure_type: int) -> bool`

### PhysicsServer3D

- added method `cone_twist_joint_get_applied_force(joint: RID) -> float const`
- added method `cone_twist_joint_get_applied_torque(joint: RID) -> float const`
- added method `generic_6dof_joint_get_applied_force(joint: RID) -> float const`
- added method `generic_6dof_joint_get_applied_torque(joint: RID) -> float const`
- added method `hinge_joint_get_applied_force(joint: RID) -> float const`
- added method `hinge_joint_get_applied_torque(joint: RID) -> float const`
- added method `pin_joint_get_applied_force(joint: RID) -> float const`
- added method `slider_joint_get_applied_force(joint: RID) -> float const`
- added method `slider_joint_get_applied_torque(joint: RID) -> float const`

### PhysicsServer3DExtension

- added method `_cone_twist_joint_get_applied_force(joint: RID) -> float virtual required const`
- added method `_cone_twist_joint_get_applied_torque(joint: RID) -> float virtual required const`
- added method `_generic_6dof_joint_get_applied_force(joint: RID) -> float virtual required const`
- added method `_generic_6dof_joint_get_applied_torque(joint: RID) -> float virtual required const`
- added method `_hinge_joint_get_applied_force(joint: RID) -> float virtual required const`
- added method `_hinge_joint_get_applied_torque(joint: RID) -> float virtual required const`
- added method `_pin_joint_get_applied_force(joint: RID) -> float virtual required const`
- added method `_slider_joint_get_applied_force(joint: RID) -> float virtual required const`
- added method `_slider_joint_get_applied_torque(joint: RID) -> float virtual required const`

### PinJoint3D

- added method `get_applied_force() -> float const`

### PopupMenu

- added property `search_bar_highlights_enabled: bool = true`

### ProjectSettings

- added property `debug/gdscript/warnings/implicit_conversion_causes_copy: int = 1`
- added property `debug/gdscript/warnings/rpc_not_on_node: int = 2`
- added property `xr/openxr/application_name: String = ""`
- added property `xr/openxr/application_version: int = 1`
- changed property `rendering/occlusion_culling/bvh_build_quality: int = 2` -> `rendering/occlusion_culling/bvh_build_quality: int = 1`

### ResourceImporterDynamicFont

- added property `use_missing_glyph: bool = false`

### SliderJoint3D

- added method `get_applied_force() -> float const`
- added method `get_applied_torque() -> float const`

### SpinBox

- added property `focus_mode: int = 2`

### SpringBoneCollision3D

- added constant `COLLIDE_MODE_CHAIN = 2 [CollideMode]`
- added constant `COLLIDE_MODE_INSIDE = 1 [CollideMode]`
- added constant `COLLIDE_MODE_JOINT = 0 [CollideMode]`

### SpringBoneCollisionCapsule3D

- added property `collide_mode: int = 0`
- changed property `inside: bool = false` -> `inside: bool`
- deprecated `inside`: Use `collide_mode` instead.

### SpringBoneCollisionSphere3D

- added property `collide_mode: int = 0`
- changed property `inside: bool = false` -> `inside: bool`
- deprecated `inside`: Use `collide_mode` instead.

### SurfaceTool

- added method `get_index_count() -> int const`
- added method `get_vertex_count() -> int const`

### SystemFont

- added property `use_missing_glyph: bool = false`

### TextServer

- added method `font_get_use_missing_glyph(font_rid: RID) -> bool const`
- added method `font_set_use_missing_glyph(font_rid: RID, use_missing_glyph: bool) -> void`

### TextServerExtension

- added method `_font_get_use_missing_glyph(font_rid: RID) -> bool virtual const`
- added method `_font_set_use_missing_glyph(font_rid: RID, use_missing_glyph: bool) -> void virtual`

### Tree

- changed property `drop_mode_flags: int = 0` -> `drop_mode_flags: int`

### Window

- added signal `hinge_status_changed(status: int, angle: float)`

### ZIPPacker

- added method `open_file(path: String, zip64: bool = false, permissions: int = 420, modified_time: int = 0) -> int`
- deprecated `start_file`: This method does not support ZIP64. Use `open_file` instead.

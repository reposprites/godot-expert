# OpenXRSpatialAnchorCapability (Godot 4.8)

Inherits: `OpenXRExtensionWrapper`
New in 4.6

Implementation for handling spatial entity anchor logic.

## Methods

- `create_default_persistence_context(user_callback: Callable = Callable()) -> OpenXRFutureResult` *(since 4.7)*: Calls `create_persistence_context` with a configuration that likely works with the XR runtime.
- `create_new_anchor(transform: Transform3D, spatial_context: RID = RID(), next: OpenXRStructureBase = null) -> OpenXRAnchorTracker`: Creates a new anchor that will be tracked by the XR runtime. The `transform` should be a transform in the local space of your `XROrigin3D` node. If `spatial_context` is not specified the default will be used, this requires `ProjectSettings.xr/openxr/extensions/spatial_entity/enable_builtin_anchor_detection` to be set. The returned tracker will track the location in case our reference space changes.
- `create_persistence_context(scope: int, user_callback: Callable = Callable()) -> OpenXRFutureResult`: Creates a new persistence context for storing persistent data.
- `do_entity_update(spatial_context: RID, component_data: OpenXRSpatialComponentData[], next_snapshot_create: OpenXRStructureBase = null, next_snapshot_query: OpenXRStructureBase = null) -> void` *(since 4.7)*: Calls `OpenXRSpatialEntityExtension.update_spatial_entities` and `OpenXRSpatialEntityExtension.query_snapshot` with the anchor entities associated with `spatial_context`.
- `free_persistence_context(persistence_context: RID) -> void`: Frees a persistence context previously created with `create_persistence_context`.
- `get_persistence_context_handle(persistence_context: RID) -> int const`: Returns the internal handle for this persistence context.
- `is_persistence_scope_supported(scope: int) -> bool`: Returns `true` if this persistence scope is supported by our spatial anchor capability.
- `is_spatial_anchor_supported() -> bool`: Returns `true` if spatial anchors are supported by the hardware. Only returns a valid value after OpenXR has been initialized.
- `is_spatial_persistence_supported() -> bool`: Returns `true` if persistent spatial anchors are supported by the hardware. Only returns a valid value after OpenXR has been initialized.
- `persist_anchor(anchor_tracker: OpenXRAnchorTracker, persistence_context: RID = RID(), user_callback: Callable = Callable()) -> OpenXRFutureResult`: Changes this anchor into a persistent anchor. This means its location will be stored on the device and the anchor will be restored the next time your application starts. If `persistence_context` is not specified the default will be used, this requires `ProjectSettings.xr/openxr/extensions/spatial_entity/enable_builtin_anchor_detection` to be set.
- `remove_anchor(anchor_tracker: OpenXRAnchorTracker) -> void`: Remove an anchor previously created with `create_new_anchor`. If this anchor was persistent you must first call `unpersist_anchor` and await its callback.
- `start_entity_discovery(spatial_context: RID, component_data: OpenXRSpatialComponentData[], next_snapshot_create: OpenXRStructureBase = null, next_snapshot_query: OpenXRStructureBase = null, user_callback: Callable = Callable()) -> OpenXRFutureResult` *(since 4.7)*: Calls `OpenXRSpatialEntityExtension.discover_spatial_entities` and `OpenXRSpatialEntityExtension.query_snapshot` with the anchor entities associated with `spatial_context`.
- `unpersist_anchor(anchor_tracker: OpenXRAnchorTracker, persistence_context: RID = RID(), user_callback: Callable = Callable()) -> OpenXRFutureResult`: Removes the persistent data from this anchor. The runtime will not recreate the anchor when your application restarts. If `persistence_context` is not specified the default will be used, this requires `ProjectSettings.xr/openxr/extensions/spatial_entity/enabled` to be set.

## Constants

- `PERSISTENCE_SCOPE_SYSTEM_MANAGED = 1 [PersistenceScope]`: Provides the application with read-only access (i.e. application cannot modify this scope) to spatial entities persisted and managed by the system. The application can use the UUID in the persistence component for this scope to correlate entities across spatial contexts and device reboots.
- `PERSISTENCE_SCOPE_LOCAL_ANCHORS = 1000781000 [PersistenceScope]`: Persistence operations and data access is limited to spatial anchors, on the same device, for the same user and same app (using `persist_anchor` and `unpersist_anchor` functions)

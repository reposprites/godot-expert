# OpenXRSpatialPlaneTrackingCapability (Godot 4.8)

Inherits: `OpenXRExtensionWrapper`
New in 4.6

Implementation for handling spatial entity plane tracking logic.

## Methods

- `get_built_in_tracking_state() -> int` *(since 4.8)*: Returns the state of the built-in tracking system.
- `is_supported() -> bool`: Returns `true` if plane tracking is supported by the current device.
- `start_built_in_tracking() -> bool` *(since 4.8)*: Starts the built-in plane tracking logic. This will fail if built-in tracking is already enabled.
- `start_entity_discovery(spatial_context: RID, component_data: OpenXRSpatialComponentData[], next_snapshot_create: OpenXRStructureBase = null, next_snapshot_query: OpenXRStructureBase = null, user_callback: Callable = Callable()) -> OpenXRFutureResult` *(since 4.7)*: Calls `OpenXRSpatialEntityExtension.discover_spatial_entities` and `OpenXRSpatialEntityExtension.query_snapshot` with the plane entities associated with `spatial_context`.
- `stop_built_in_tracking(clear_trackers: bool = true) -> void` *(since 4.8)*: Stops the built-in plane tracking logic.

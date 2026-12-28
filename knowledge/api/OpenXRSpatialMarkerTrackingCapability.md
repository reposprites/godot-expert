# OpenXRSpatialMarkerTrackingCapability (Godot 4.8)

Inherits: `OpenXRExtensionWrapper`
New in 4.6

Implementation for handling spatial entity marker tracking logic.

## Methods

- `do_entity_update(spatial_context: RID, component_data: OpenXRSpatialComponentData[], next_snapshot_create: OpenXRStructureBase = null, next_snapshot_query: OpenXRStructureBase = null) -> void` *(since 4.7)*: Calls `OpenXRSpatialEntityExtension.update_spatial_entities` and `OpenXRSpatialEntityExtension.query_snapshot` with the marker entities associated with `spatial_context`.
- `get_built_in_tracking_state() -> int` *(since 4.8)*: Returns the state of the built-in tracking system.
- `is_april_tag_supported() -> bool`: Returns `true` if April tag marker tracking is supported by the current device.
- `is_aruco_supported() -> bool`: Returns `true` if ArUco marker tracking is supported by the current device.
- `is_micro_qrcode_supported() -> bool`: Returns `true` if micro QR code marker tracking is supported by the current device.
- `is_qrcode_supported() -> bool`: Returns `true` if QR code marker tracking is supported by the current device.
- `start_built_in_tracking(marker_types: int) -> bool` *(since 4.8)*: Starts the built-in marker tracking logic for the specified marker types. This will fail if built-in tracking is already enabled.
- `start_entity_discovery(spatial_context: RID, component_data: OpenXRSpatialComponentData[], next_snapshot_create: OpenXRStructureBase = null, next_snapshot_query: OpenXRStructureBase = null, user_callback: Callable = Callable()) -> OpenXRFutureResult` *(since 4.7)*: Calls `OpenXRSpatialEntityExtension.discover_spatial_entities` and `OpenXRSpatialEntityExtension.query_snapshot` with the marker entities associated with `spatial_context`.
- `stop_built_in_tracking(clear_trackers: bool = true) -> void` *(since 4.8)*: Stops the built-in marker tracking logic.

## Constants

- `MARKER_QR_CODE = 1 [MarkerTypeFlags]` *(since 4.8)*: QR Code.
- `MARKER_MICRO_QR_CODE = 2 [MarkerTypeFlags]` *(since 4.8)*: Micro QR Code.
- `MARKER_ARUCO = 4 [MarkerTypeFlags]` *(since 4.8)*: ArUco marker.
- `MARKER_APRIL_TAG = 8 [MarkerTypeFlags]` *(since 4.8)*: April tag.

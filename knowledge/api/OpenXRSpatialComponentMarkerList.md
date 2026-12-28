# OpenXRSpatialComponentMarkerList (Godot 4.8)

Inherits: `OpenXRSpatialComponentData`
New in 4.6

Object for storing the queries marker result data.

## Methods

- `get_marker_data(snapshot: RID, index: int) -> Variant const`: Returns either a `String` or a `PackedByteArray` buffer with data for the marker at this `index`. Only applicable for QR code markers.
- `get_marker_id(index: int) -> int const`: Returns the marker ID for the marker at this `index`. Only applicable for ArUco or April Tag markers.
- `get_marker_type(index: int) -> int const`: Returns the marker type for the marker at this `index`.

## Constants

- `MARKER_TYPE_UNKNOWN = 0 [MarkerType]`: Unknown or unset marker type.
- `MARKER_TYPE_QRCODE = 1 [MarkerType]`: Marker based on a QR code.
- `MARKER_TYPE_MICRO_QRCODE = 2 [MarkerType]`: Marker based on a micro QR code.
- `MARKER_TYPE_ARUCO = 3 [MarkerType]`: Marker based on an ArUco code.
- `MARKER_TYPE_APRIL_TAG = 4 [MarkerType]`: Marker based on an April Tag.
- `MARKER_TYPE_MAX = 5 [MarkerType]`: Maximum value for this enum.

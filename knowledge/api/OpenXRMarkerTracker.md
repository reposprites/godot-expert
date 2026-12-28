# OpenXRMarkerTracker (Godot 4.8)

Inherits: `OpenXRSpatialEntityTracker`
New in 4.6

Spatial entity tracker for our spatial entity marker tracking extension.

## Properties

- `bounds_size: Vector2 = Vector2(0, 0)`: The bounds size for this marker.
- `marker_id: int = 0`: The marker ID for this marker, this is only returned for ArUco and April Tag markers. Call `get_marker_data` for QRCode markers.
- `marker_type: int = 0`: The type of marker.

## Methods

- `get_marker_data() -> Variant const`: Returns the marker data for this marker. This can return a `String` or `PackedByteArray`. Only applicable to QR Code based markers.
- `set_marker_data(marker_data: Variant) -> void`: Sets the marker data for this marker.

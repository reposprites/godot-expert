# OpenXRAnchorTracker (Godot 4.8)

Inherits: `OpenXRSpatialEntityTracker`
New in 4.6

Positional tracker for our spatial entity anchor extension.

## Properties

- `uuid: String = ""`: The UUID provided for persistent anchors.

## Methods

- `has_uuid() -> bool const`: Returns `true` if a non-zero UUID is set.

## Signals

- `uuid_changed()`: Emitted when the UUID for this anchor was changed.

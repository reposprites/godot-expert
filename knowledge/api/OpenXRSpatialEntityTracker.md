# OpenXRSpatialEntityTracker (Godot 4.8)

Inherits: `XRPositionalTracker`
New in 4.6

Base class for Positional trackers managed by OpenXR's spatial entity extensions.

## Properties

- `entity: RID = RID()`: The spatial entity associated with this tracker.
- `spatial_tracking_state: int = 2`: The spatial tracking state for this tracker.
- `type: int = 8`

## Methods

- `add_next(next: OpenXRStructureBase) -> void` *(since 4.7)*: Adds a new `OpenXRStructureBase` to the next-chain.
- `get_next() -> OpenXRStructureBase const` *(since 4.7)*: Gets the head `OpenXRStructureBase` in the next-chain.
- `get_spatial_context() -> RID const` *(since 4.7)*: Gets the spatial context used to create this `OpenXRSpatialEntityTracker`.
- `remove_next(next: OpenXRStructureBase) -> void` *(since 4.7)*: Removes a `next` object previously added in `add_next` from the next-chain.
- `set_spatial_context(spatial_context: RID) -> void` *(since 4.7)*: Sets the spatial context used to create this tracker.

## Signals

- `next_changed()` *(since 4.7)*: Emitted when the next-chain changes, from either `add_next` or `remove_next`.
- `spatial_tracking_state_changed(spatial_tracking_state: int)`

## Constants

- `ENTITY_TRACKING_STATE_STOPPED = 1 [EntityTrackingState]`: This anchor has stopped tracking.
- `ENTITY_TRACKING_STATE_PAUSED = 2 [EntityTrackingState]`: Tracking is currently paused.
- `ENTITY_TRACKING_STATE_TRACKING = 3 [EntityTrackingState]`: This anchor is currently being tracked.

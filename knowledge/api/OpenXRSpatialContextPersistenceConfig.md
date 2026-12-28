# OpenXRSpatialContextPersistenceConfig (Godot 4.8)

Inherits: `OpenXRStructureBase`
New in 4.6

Configuration header for spatial persistence.

## Methods

- `add_persistence_context(persistence_context: RID) -> void`: Adds a persistence context to this configuration. You must add at least one persistence context to create a valid configuration. You can create a persistence context by calling `OpenXRSpatialAnchorCapability.create_persistence_context`.
- `get_persistence_contexts() -> Array const` *(since 4.7)*: Gets the persistence context(s) (as `RID`s) received by `add_persistence_context`.
- `remove_persistence_context(persistence_context: RID) -> void`: Removes a persistence context.

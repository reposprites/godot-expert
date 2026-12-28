# OpenXRSpatialQueryResultData (Godot 4.8)

Inherits: `OpenXRSpatialComponentData`
New in 4.6

Object for storing the main query result data.

## Methods

- `get_capacity() -> int const`: Returns the number of entities that were retrieved.
- `get_entity_id(index: int) -> int const`: Returns the entity id (`XrSpatialEntityIdEXT`) for the entity at this `index`.
- `get_entity_state(index: int) -> int const`: Returns the entity state for the entity at this `index`.

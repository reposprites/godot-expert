# OpenXRSpatialComponentData (Godot 4.8)

Inherits: `RefCounted`
New in 4.6

Object for storing OpenXR spatial entity component data.

## Methods

- `_get_component_type() -> int virtual const`: Return the component type for the component we store data for.
- `_get_structure_data(next: int) -> int virtual`: Return a pointer to the structure data that will be submitted along with the snapshot query. This pointer must remain valid as long as this object is instantiated.
- `_set_capacity(capacity: int) -> void virtual`: Sets the expected capacity as provided by the spatial entities query system. Buffers should be initialized with the correct storage.
- `get_component_type() -> int const` *(since 4.7)*: Gets this `OpenXRSpatialComponentData`'s `XrSpatialComponentTypeEXT`.
- `set_capacity(capacity: int) -> void`: Sets the expected capacity as provided by the spatial entities query system. Buffers should be initialized with the correct storage.

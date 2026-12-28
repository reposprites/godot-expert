# OpenXRSpatialCapabilityConfigurationBaseHeader (Godot 4.8)

Inherits: `RefCounted`
New in 4.6

Wrapper base class for OpenXR Spatial Capability Configuration headers.

## Methods

- `_get_configuration() -> int virtual`: Return a pointer (encoded as an `int64_t`) to a struct holding the spatial capability configuration data. The memory for this struct should remain accessible as long as this object remains instantiated.
- `_has_valid_configuration() -> bool virtual const`: Return `true` if this object contains a valid configuration that can be retrieved when calling `_get_configuration`.
- `get_configuration() -> int` *(since 4.7)*: Gets a pointer to the `XrSpatialCapabilityConfigurationBaseHeaderEXT` struct.
- `has_valid_configuration() -> bool const`: Returns `true` if this object contains a valid configuration that can be used when calling `OpenXRSpatialEntityExtension.create_spatial_context`.

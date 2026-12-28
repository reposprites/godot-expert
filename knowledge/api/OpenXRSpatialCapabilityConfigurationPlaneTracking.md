# OpenXRSpatialCapabilityConfigurationPlaneTracking (Godot 4.8)

Inherits: `OpenXRSpatialCapabilityConfigurationBaseHeader`
New in 4.6

Configuration header for plane tracking.

## Methods

- `get_enabled_components() -> PackedInt64Array const`: Returns the components enabled by this configuration.
- `supports_labels() -> bool`: Returns `true` if we support the plane semantic label component (only valid after the OpenXR session has started). You can query these using the `OpenXRSpatialComponentPlaneSemanticLabelList` data object.
- `supports_mesh_2d() -> bool`: Returns `true` if we support the mesh 2D component (only valid after the OpenXR session has started). You can query these using the `OpenXRSpatialComponentMesh2DList` data object.
- `supports_polygons() -> bool`: Returns `true` if we support the polygon 2D component (only valid after the OpenXR session has started). You can query these using the `OpenXRSpatialComponentPolygon2DList` data object.

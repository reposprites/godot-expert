# OpenXRStructureBase (Godot 4.8)

Inherits: `RefCounted`
New in 4.6

Object for storing OpenXR structure data.

## Properties

- `next: OpenXRStructureBase`: Setting another structure object here chains these structures together to extend the API functionality. Consult the OpenXR documentation for which structures can be used with a given API call.

## Methods

- `_get_header(next: int) -> int virtual`
- `get_header(next: int) -> int` *(since 4.8)*: Returns the structure pointer (any OpenXR structure that has an `XrStructureType`) used for this structure. The pointer is valid as long as the instance exists.
- `get_structure_type() -> int`: Returns the structure type (OpenXR `XrStructureType`) used for this structure.

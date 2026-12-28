# RefCounted (Godot 4.8)

Inherits: `Object`

Base class for reference-counted objects.

## Methods

- `get_reference_count() -> int const`: Returns the current reference count.
- `init_ref() -> bool`: Initializes the internal reference counter. Use this only if you really know what you are doing.
- `reference() -> bool`: Increments the internal reference counter. Use this only if you really know what you are doing.
- `unreference() -> bool`: Decrements the internal reference counter. Use this only if you really know what you are doing.

# PackedDataContainerRef (Godot 4.8)

Inherits: `RefCounted`
**Deprecated**: Use `@GlobalScope.var_to_bytes` or `FileAccess.store_var` instead. To enable data compression, use `PackedByteArray.compress` or `FileAccess.open_compressed`.

An internal class used by `PackedDataContainer` to pack nested arrays and dictionaries.

## Methods

- `size() -> int const`: Returns the size of the packed container (see `Array.size` and `Dictionary.size`).

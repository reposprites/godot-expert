# PackedDataContainer (Godot 4.8)

Inherits: `Resource`
**Deprecated**: Use `@GlobalScope.var_to_bytes` or `FileAccess.store_var` instead. To enable data compression, use `PackedByteArray.compress` or `FileAccess.open_compressed`.

Efficiently packs and serializes `Array` or `Dictionary`.

## Methods

- `pack(value: Variant) -> int`: Packs the given container into a binary representation. The `value` must be either `Array` or `Dictionary`, any other type will result in invalid data error.
- `size() -> int const`: Returns the size of the packed container (see `Array.size` and `Dictionary.size`).

## Removed (do NOT use, old AI training data may still suggest these)

- `__data__: PackedByteArray = PackedByteArray()` (last seen in 4.0)

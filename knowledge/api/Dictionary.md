# Dictionary (Godot 4.8)


A built-in data structure that holds key-value pairs.

## Methods

- `assign(dictionary: Dictionary) -> void` *(since 4.4)*: Assigns elements of another `dictionary` into the dictionary. Resizes the dictionary to match `dictionary`. Performs type conversions if the dictionary is typed.
- `clear() -> void`: Clears the dictionary, removing all entries from it.
- `duplicate(deep: bool = false) -> Dictionary const`: Returns a new copy of the dictionary.
- `duplicate_deep(deep_subresources_mode: int = 1) -> Dictionary const` *(since 4.5)*: Duplicates this dictionary, deeply, like `duplicate` when passing `true`, with extra control over how subresources are handled.
- `erase(key: Variant) -> bool`: Removes the dictionary entry by key, if it exists. Returns `true` if the given `key` existed in the dictionary, otherwise `false`.
- `find_key(value: Variant) -> Variant const`: Finds and returns the first key whose associated value is equal to `value`, or `null` if it is not found.
- `get(key: Variant, default: Variant = null) -> Variant const`: Returns the corresponding value for the given `key` in the dictionary. If the `key` does not exist, returns `default`, or `null` if the parameter is omitted.
- `get_or_add(key: Variant, default: Variant = null) -> Variant` *(since 4.3)*: Gets a value and ensures the key is set. If the `key` exists in the dictionary, this behaves like `get`. Otherwise, the `default` value is inserted into the dictionary and returned.
- `get_typed_key_builtin() -> int const` *(since 4.4)*: Returns the built-in `Variant` type of the typed dictionary's keys as a `Variant.Type` constant. If the keys are not typed, returns `TYPE_NIL`. See also `is_typed_key`.
- `get_typed_key_class_name() -> StringName const` *(since 4.4)*: Returns the `built-in` class name of the typed dictionary's keys, if the built-in `Variant` type is `TYPE_OBJECT`. Otherwise, returns an empty `StringName`. See also `is_typed_key` and `Object.get_class`.
- `get_typed_key_script() -> Variant const` *(since 4.4)*: Returns the `Script` instance associated with this typed dictionary's keys, or `null` if it does not exist. See also `is_typed_key`.
- `get_typed_value_builtin() -> int const` *(since 4.4)*: Returns the built-in `Variant` type of the typed dictionary's values as a `Variant.Type` constant. If the values are not typed, returns `TYPE_NIL`. See also `is_typed_value`.
- `get_typed_value_class_name() -> StringName const` *(since 4.4)*: Returns the `built-in` class name of the typed dictionary's values, if the built-in `Variant` type is `TYPE_OBJECT`. Otherwise, returns an empty `StringName`. See also `is_typed_value` and `Object.get_class`.
- `get_typed_value_script() -> Variant const` *(since 4.4)*: Returns the `Script` instance associated with this typed dictionary's values, or `null` if it does not exist. See also `is_typed_value`.
- `has(key: Variant) -> bool const`: Returns `true` if the dictionary contains an entry with the given `key`.
- `has_all(keys: Array) -> bool const`: Returns `true` if the dictionary contains all keys in the given `keys` array.
- `hash() -> int const`: Returns a hashed 32-bit integer value representing the dictionary contents.
- `is_empty() -> bool const`: Returns `true` if the dictionary is empty (its size is `0`). See also `size`.
- `is_read_only() -> bool const`: Returns `true` if the dictionary is read-only. See `make_read_only`. Dictionaries are automatically read-only if declared with `const` keyword.
- `is_same_typed(dictionary: Dictionary) -> bool const` *(since 4.4)*: Returns `true` if the dictionary is typed the same as `dictionary`.
- `is_same_typed_key(dictionary: Dictionary) -> bool const` *(since 4.4)*: Returns `true` if the dictionary's keys are typed the same as `dictionary`'s keys.
- `is_same_typed_value(dictionary: Dictionary) -> bool const` *(since 4.4)*: Returns `true` if the dictionary's values are typed the same as `dictionary`'s values.
- `is_typed() -> bool const` *(since 4.4)*: Returns `true` if the dictionary is typed. Typed dictionaries can only store keys/values of their associated type and provide type safety for the `[]` operator. Methods of typed dictionary still return `Variant`.
- `is_typed_key() -> bool const` *(since 4.4)*: Returns `true` if the dictionary's keys are typed.
- `is_typed_value() -> bool const` *(since 4.4)*: Returns `true` if the dictionary's values are typed.
- `keys() -> Array const`: Returns the list of keys in the dictionary.
- `make_read_only() -> void`: Makes the dictionary read-only, i.e. disables modification of the dictionary's contents. Does not apply to nested content, e.g. content of nested dictionaries.
- `merge(dictionary: Dictionary, overwrite: bool = false) -> void`: Adds entries from `dictionary` to this dictionary. By default, duplicate keys are not copied over, unless `overwrite` is `true`.
- `merged(dictionary: Dictionary, overwrite: bool = false) -> Dictionary const` *(since 4.3)*: Returns a copy of this dictionary merged with the other `dictionary`. By default, duplicate keys are not copied over, unless `overwrite` is `true`. See also `merge`.
- `recursive_equal(dictionary: Dictionary, recursion_count: int) -> bool const` *(since 4.3)*: Returns `true` if the two dictionaries contain the same keys and values, inner `Dictionary` and `Array` keys and values are compared recursively.
- `set(key: Variant, value: Variant) -> bool` *(since 4.4)*: Sets the value of the element at the given `key` to the given `value`. Returns `true` if the value is set successfully. Fails and returns `false` if the dictionary is read-only, or if `key` and `value` don't match the dictionary's types. This is the same as using the `[]` operator (`dict[key] = value`).
- `size() -> int const`: Returns the number of entries in the dictionary. Empty dictionaries (`{ }`) always return `0`. See also `is_empty`.
- `sort() -> void` *(since 4.4)*: Sorts the dictionary in ascending order, by key. The final order is dependent on the "less than" (`<`) comparison between keys.
- `values() -> Array const`: Returns the list of values in this dictionary.

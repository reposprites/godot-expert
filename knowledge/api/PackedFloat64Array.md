# PackedFloat64Array (Godot 4.8)


A packed array of 64-bit floating-point values.

## Methods

- `append(value: float) -> bool`: Appends an element at the end of the array (alias of `push_back`).
- `append_array(array: PackedFloat64Array) -> void`: Appends a `PackedFloat64Array` at the end of this array.
- `bsearch(value: float, before: bool = true) -> int const`: Finds the index of an existing value (or the insertion index that maintains sorting order, if the value is not yet present in the array) using binary search. Optionally, a `before` specifier can be passed. If `false`, the returned index comes after all existing entries of the value in the array.
- `clear() -> void`: Clears the array. This is equivalent to using `resize` with a size of `0`.
- `count(value: float) -> int const`: Returns the number of times an element is in the array.
- `duplicate() -> PackedFloat64Array const`: Creates a copy of the array, and returns it.
- `erase(value: float) -> bool` *(since 4.5)*: Removes the first occurrence of a value from the array and returns `true`. If the value does not exist in the array, nothing happens and `false` is returned. To remove an element by index, use `remove_at` instead.
- `fill(value: float) -> void`: Assigns the given value to all elements in the array. This can typically be used together with `resize` to create an array with a given size and initialized elements.
- `find(value: float, from: int = 0) -> int const`: Searches the array for a value and returns its index or `-1` if not found. Optionally, the initial search index can be passed.
- `get(index: int) -> float const` *(since 4.4)*: Returns the 64-bit float at the given `index` in the array. If `index` is out-of-bounds or negative, this method fails and returns `0.0`.
- `has(value: float) -> bool const`: Returns `true` if the array contains `value`.
- `insert(at_index: int, value: float) -> int`: Inserts a new element at a given position in the array. The position must be valid, or at the end of the array (`idx == size()`).
- `is_empty() -> bool const`: Returns `true` if the array is empty.
- `push_back(value: float) -> bool`: Appends an element at the end of the array.
- `remove_at(index: int) -> void`: Removes an element from the array by index. If `index` is out-of-bounds or negative, this method fails.
- `resize(new_size: int) -> int`: Sets the size of the array. If the array is grown, reserves elements at the end of the array. If the array is shrunk, truncates the array to the new size. Calling `resize` once and assigning the new values is faster than adding new elements one by one.
- `reverse() -> void`: Reverses the order of the elements in the array.
- `rfind(value: float, from: int = -1) -> int const`: Searches the array in reverse order. Optionally, a start search index can be passed. If negative, the start index is considered relative to the end of the array.
- `set(index: int, value: float) -> void`: Changes the float at the given index.
- `size() -> int const`: Returns the number of elements in the array.
- `slice(begin: int, end: int = 2147483647) -> PackedFloat64Array const`: Returns the slice of the `PackedFloat64Array`, from `begin` (inclusive) to `end` (exclusive), as a new `PackedFloat64Array`.
- `sort() -> void`: Sorts the elements of the array in ascending order.
- `to_byte_array() -> PackedByteArray const`: Returns a copy of the data converted to a `PackedByteArray`, where each element has been encoded as 8 bytes.

# Array (Godot 4.8)


A built-in data structure that holds a sequence of elements.

## Methods

- `all(callable: Callable) -> bool const`: Calls the given `Callable` on each element in the array and returns `true` if the `Callable` returns `true` for `all` elements in the array. If the `Callable` returns `false` for one array element or more, this method returns `false`.
- `any(callable: Callable) -> bool const`: Calls the given `Callable` on each element in the array and returns `true` if the `Callable` returns `true` for `one or more` elements in the array. If the `Callable` returns `false` for all elements in the array, this method returns `false`.
- `append(value: Variant) -> void`: Appends `value` at the end of the array (alias of `push_back`).
- `append_array(array: Array) -> void`: Appends another `array` at the end of this array.
- `assign(array: Array) -> void`: Assigns elements of another `array` into the array. Resizes the array to match `array`. Performs type conversions if the array is typed.
- `back() -> Variant const`: Returns the last element of the array. If the array is empty, fails and returns `null`. See also `front`.
- `bsearch(value: Variant, before: bool = true) -> int const`: Returns the index of `value` in the sorted array. If it cannot be found, returns where `value` should be inserted to keep the array sorted. The algorithm used is `binary search`.
- `bsearch_custom(value: Variant, func: Callable, before: bool = true) -> int const`: Returns the index of `value` in the sorted array. If it cannot be found, returns where `value` should be inserted to keep the array sorted (using `func` for the comparisons). The algorithm used is `binary search`.
- `clear() -> void`: Removes all elements from the array. This is equivalent to using `resize` with a size of `0`.
- `count(value: Variant) -> int const`: Returns the number of times an element is in the array.
- `duplicate(deep: bool = false) -> Array const`: Returns a new copy of the array.
- `duplicate_deep(deep_subresources_mode: int = 1) -> Array const` *(since 4.5)*: Duplicates this array, deeply, like `duplicate` when passing `true`, with extra control over how subresources are handled.
- `erase(value: Variant) -> void`: Finds and removes the first occurrence of `value` from the array. If `value` does not exist in the array, nothing happens. To remove an element by index, use `remove_at` instead.
- `fill(value: Variant) -> void`: Assigns the given `value` to all elements in the array.
- `filter(callable: Callable) -> Array const`: Calls the given `Callable` on each element in the array and returns a new, filtered `Array`.
- `find(what: Variant, from: int = 0) -> int const`: Returns the index of the `first` occurrence of `what` in this array, or `-1` if there are none. The search's start can be specified with `from`, continuing to the end of the array.
- `find_custom(callable: Callable, from: int = 0) -> int const` *(since 4.4)*: Returns the index of the `first` element in the array that causes `callable` to return `true`, or `-1` if there are none. The search's start can be specified with `from`, continuing to the end of the array.
- `front() -> Variant const`: Returns the first element of the array. If the array is empty, fails and returns `null`. See also `back`.
- `get(index: int) -> Variant const` *(since 4.4)*: Returns the element at the given `index` in the array. If `index` is out-of-bounds or negative, this method fails and returns `null`.
- `get_typed_builtin() -> int const`: Returns the built-in `Variant` type of the typed array as a `Variant.Type` constant. If the array is not typed, returns `TYPE_NIL`. See also `is_typed`.
- `get_typed_class_name() -> StringName const`: Returns the `built-in` class name of the typed array, if the built-in `Variant` type `TYPE_OBJECT`. Otherwise, returns an empty `StringName`. See also `is_typed` and `Object.get_class`.
- `get_typed_script() -> Variant const`: Returns the `Script` instance associated with this typed array, or `null` if it does not exist. See also `is_typed`.
- `has(value: Variant) -> bool const`: Returns `true` if the array contains the given `value`.
- `hash() -> int const`: Returns a hashed 32-bit integer value representing the array and its contents.
- `insert(position: int, value: Variant) -> int`: Inserts a new element (`value`) at a given index (`position`) in the array. `position` should be between `0` and the array's `size`. If negative, `position` is considered relative to the end of the array.
- `is_empty() -> bool const`: Returns `true` if the array is empty (`[]`). See also `size`.
- `is_read_only() -> bool const`: Returns `true` if the array is read-only. See `make_read_only`.
- `is_same_typed(array: Array) -> bool const`: Returns `true` if this array is typed the same as the given `array`. See also `is_typed`.
- `is_typed() -> bool const`: Returns `true` if the array is typed. Typed arrays can only contain elements of a specific type, as defined by the typed array constructor. The methods of a typed array are still expected to return a generic `Variant`.
- `make_read_only() -> void`: Makes the array read-only. The array's elements cannot be overridden with different values, and their order cannot change. Does not apply to nested elements, such as dictionaries.
- `map(callable: Callable) -> Array const`: Calls the given `Callable` for each element in the array and returns a new array filled with values returned by the `callable`.
- `max() -> Variant const`: Returns the maximum value contained in the array, if all elements can be compared. Otherwise, returns `null`. See also `min`.
- `min() -> Variant const`: Returns the minimum value contained in the array, if all elements can be compared. Otherwise, returns `null`. See also `max`.
- `pick_random() -> Variant const`: Returns a random element from the array. Generates an error and returns `null` if the array is empty.
- `pop_at(position: int) -> Variant`: Removes and returns the element of the array at index `position`. If negative, `position` is considered relative to the end of the array. Returns `null` if the array is empty. If `position` is out of bounds, an error message is also generated.
- `pop_back() -> Variant`: Removes and returns the last element of the array. Returns `null` if the array is empty, without generating an error. See also `pop_front`.
- `pop_front() -> Variant`: Removes and returns the first element of the array. Returns `null` if the array is empty, without generating an error. See also `pop_back`.
- `push_back(value: Variant) -> void`: Appends an element at the end of the array. See also `push_front`.
- `push_front(value: Variant) -> void`: Adds an element at the beginning of the array. See also `push_back`.
- `reduce(callable: Callable, accum: Variant = null) -> Variant const`: Calls the given `Callable` for each element in array, accumulates the result in `accum`, then returns it.
- `remove_at(position: int) -> void`: Removes the element from the array at the given index (`position`). If the index is out of bounds, this method fails. If the index is negative, `position` is considered relative to the end of the array.
- `resize(size: int) -> int`: Sets the array's number of elements to `size`. If `size` is smaller than the array's current size, the elements at the end are removed. If `size` is greater, new default elements (usually `null`) are added, depending on the array's type.
- `reverse() -> void`: Reverses the order of all elements in the array.
- `rfind(what: Variant, from: int = -1) -> int const`: Returns the index of the `last` occurrence of `what` in this array, or `-1` if there are none. The search's start can be specified with `from`, continuing to the beginning of the array. This method is the reverse of `find`.
- `rfind_custom(callable: Callable, from: int = -1) -> int const` *(since 4.4)*: Returns the index of the `last` element of the array that causes `callable` to return `true`, or `-1` if there are none. The search's start can be specified with `from`, continuing to the beginning of the array. This method is the reverse of `find_custom`.
- `set(index: int, value: Variant) -> void` *(since 4.4)*: Sets the value of the element at the given `index` to the given `value`. This will not change the size of the array, it only changes the value at an index already in the array. This is the same as using the `[]` operator (`array` = value`).
- `shuffle() -> void`: Shuffles all elements of the array in a random order.
- `size() -> int const`: Returns the number of elements in the array. Empty arrays (`[]`) always return `0`. See also `is_empty`.
- `slice(begin: int, end: int = 2147483647, step: int = 1, deep: bool = false) -> Array const`: Returns a new `Array` containing this array's elements, from index `begin` (inclusive) to `end` (exclusive), every `step` elements.
- `sort() -> void`: Sorts the array in ascending order. The final order is dependent on the "less than" (`<`) comparison between elements.
- `sort_custom(func: Callable) -> void`: Sorts the array using a custom `Callable`.

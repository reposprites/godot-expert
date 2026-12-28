# Range (Godot 4.8)

Inherits: `Control`

Abstract base class for controls that represent a number within a range.

## Properties

- `allow_greater: bool = false`: If `true`, `value` may be greater than `max_value`.
- `allow_lesser: bool = false`: If `true`, `value` may be less than `min_value`.
- `exp_edit: bool = false`: If `true`, and `min_value` is greater or equal to `0`, `value` will be represented exponentially rather than linearly.
- `max_value: float = 100.0`: Maximum value. Range is clamped if `value` is greater than `max_value`.
- `min_value: float = 0.0`: Minimum value. Range is clamped if `value` is less than `min_value`.
- `page: float = 0.0`: Page size. Used mainly for `ScrollBar`. A `ScrollBar`'s grabber length is the `ScrollBar`'s size multiplied by `page` over the difference between `min_value` and `max_value`.
- `ratio: float`: The value mapped between 0 and 1.
- `rounded: bool = false`: If `true`, `value` will always be rounded to the nearest integer.
- `size_flags_vertical: int = 0`
- `step: float = 0.01`: If greater than `0.0`, `value` will always be rounded to a multiple of this property's value above `min_value`. For example, if `min_value` is `0.1` and step is `0.2`, then `value` is limited to `0.1`, `0.3`, `0.5`, and so on. If `rounded` is also `true`, `value` will first be rounded to a multiple of this property's value, then rounded to the nearest integer.
- `value: float = 0.0`: Range's current value. Changing this property (even via code) will trigger `value_changed` signal. Use `set_value_no_signal` if you want to avoid it.

## Methods

- `_value_changed(new_value: float) -> void virtual`: Called when the `Range`'s value is changed (following the same conditions as `value_changed`).
- `set_value_no_signal(value: float) -> void`: Sets the `Range`'s current value to the specified `value`, without emitting the `value_changed` signal.
- `share(with: Node) -> void`: Binds two `Range`s together along with any ranges previously grouped with either of them. When any of range's member variables change, it will share the new value with all other ranges in its group.
- `unshare() -> void`: Stops the `Range` from sharing its member variables with any other.

## Signals

- `changed()`: Emitted when `min_value`, `max_value`, `page`, or `step` change.
- `value_changed(value: float)`: Emitted when `value` changes. When used on a `Slider`, this is called continuously while dragging (potentially every frame). If you are performing an expensive operation in a function connected to `value_changed`, consider using a `debouncing` `Timer` to call the function less often.

# Expression (Godot 4.8)

Inherits: `RefCounted`

A class that stores an expression you can execute.

## Methods

- `execute(inputs: Array = [], base_instance: Object = null, show_error: bool = true, const_calls_only: bool = false) -> Variant`: Executes the expression that was previously parsed by `parse` and returns the result. Before you use the returned object, you should check if the method failed by calling `has_execute_failed`.
- `get_error_text() -> String const`: Returns the error text if `parse` or `execute` has failed.
- `has_execute_failed() -> bool const`: Returns `true` if `execute` has failed.
- `parse(expression: String, input_names: PackedStringArray = PackedStringArray()) -> int`: Parses the expression and returns an `Error` code.

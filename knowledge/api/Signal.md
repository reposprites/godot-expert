# Signal (Godot 4.8)


A built-in type representing a signal of an `Object`.

## Methods

- `connect(callable: Callable, flags: int = 0) -> int`: Connects this signal to the specified `callable`. Optional `flags` can be also added to configure the connection's behavior (see `Object.ConnectFlags` constants). You can provide additional arguments to the connected `callable` by using `Callable.bind`. Returns `OK` if the signal was successfully connected, or `ERR_INVALID_PARAMETER` if the `Callable` is null or invalid.
- `disconnect(callable: Callable) -> void`: Disconnects this signal from the specified `Callable`. If the connection does not exist, prints an error. Use `is_connected` to make sure that the connection exists.
- `emit() -> void vararg const`: Emits this signal. All `Callable`s connected to this signal will be triggered. This method supports a variable number of arguments, so parameters can be passed as a comma separated list.
- `get_connections() -> Array const`: Returns an `Array` of connections for this signal. Each connection is represented as a `Dictionary` that contains three entries:
- `get_name() -> StringName const`: Returns the name of this signal.
- `get_object() -> Object const`: Returns the object emitting this signal.
- `get_object_id() -> int const`: Returns the ID of the object emitting this signal (see `Object.get_instance_id`).
- `has_connections() -> bool const` *(since 4.4)*: Returns `true` if any `Callable` is connected to this signal.
- `is_connected(callable: Callable) -> bool const`: Returns `true` if the specified `Callable` is connected to this signal.
- `is_null() -> bool const`: Returns `true` if this `Signal` has no object and the signal name is empty. Equivalent to `signal == Signal()`.

# NavigationServer2DManager (Godot 4.8)

Inherits: `Object`
New in 4.6

A singleton for managing `NavigationServer2D` implementations.

## Methods

- `register_server(name: String, create_callback: Callable) -> void`: Registers a `NavigationServer2D` implementation by passing a `name` and a `Callable` that returns a `NavigationServer2D` object.
- `set_default_server(name: String, priority: int) -> void`: Sets the default `NavigationServer2D` implementation to the one identified by `name`, if `priority` is greater than the priority of the current default implementation.

# NavigationServer3DManager (Godot 4.8)

Inherits: `Object`
New in 4.6

A singleton for managing `NavigationServer3D` implementations.

## Methods

- `register_server(name: String, create_callback: Callable) -> void`: Registers a `NavigationServer3D` implementation by passing a `name` and a `Callable` that returns a `NavigationServer3D` object.
- `set_default_server(name: String, priority: int) -> void`: Sets the default `NavigationServer3D` implementation to the one identified by `name`, if `priority` is greater than the priority of the current default implementation.

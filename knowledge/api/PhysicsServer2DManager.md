# PhysicsServer2DManager (Godot 4.8)

Inherits: `Object`

A singleton for managing `PhysicsServer2D` implementations.

## Methods

- `register_server(name: String, create_callback: Callable) -> void`: Register a `PhysicsServer2D` implementation by passing a `name` and a `Callable` that returns a `PhysicsServer2D` object.
- `set_default_server(name: String, priority: int) -> void`: Set the default `PhysicsServer2D` implementation to the one identified by `name`, if `priority` is greater than the priority of the current default implementation.

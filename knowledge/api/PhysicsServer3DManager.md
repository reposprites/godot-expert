# PhysicsServer3DManager (Godot 4.8)

Inherits: `Object`

A singleton for managing `PhysicsServer3D` implementations.

## Methods

- `register_server(name: String, create_callback: Callable) -> void`: Register a `PhysicsServer3D` implementation by passing a `name` and a `Callable` that returns a `PhysicsServer3D` object.
- `set_default_server(name: String, priority: int) -> void`: Set the default `PhysicsServer3D` implementation to the one identified by `name`, if `priority` is greater than the priority of the current default implementation.

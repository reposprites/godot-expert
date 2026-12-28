# JavaClassWrapper (Godot 4.8)

Inherits: `Object`

Provides access to the Java Native Interface.

## Methods

- `create_proxy(object: Object, interfaces: PackedStringArray) -> JavaObject` *(since 4.7)*: Creates a `JavaObject` implementing the given Java interfaces using the given `Object` as the implementation.
- `create_sam_callback(sam_interface: String, callable: Callable) -> JavaObject` *(since 4.7)*: Creates a `JavaObject` implementing the Java Single Abstract Method (SAM) interface using the Godot `Callable` as the implementation.
- `get_exception() -> JavaObject` *(since 4.4)*: Returns the Java exception from the last call into a Java class. If there was no exception, it will return `null`.
- `wrap(name: String) -> JavaClass`: Wraps a class defined in Java, and returns it as a `JavaClass` `Object` type that Godot can interact with.

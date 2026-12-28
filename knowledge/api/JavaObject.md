# JavaObject (Godot 4.8)

Inherits: `RefCounted`
New in 4.4

Represents an object from the Java Native Interface.

## Methods

- `get_java_class() -> JavaClass const`: Returns the `JavaClass` that this object is an instance of.
- `has_java_method(method: StringName) -> bool const` *(since 4.6)*: Returns `true` if the given `method` name exists in the object's Java methods.

# JavaClass (Godot 4.8)

Inherits: `RefCounted`

Represents a class from the Java Native Interface.

## Methods

- `get_java_class_name() -> String const` *(since 4.4)*: Returns the Java class name.
- `get_java_method_list() -> Dictionary[] const` *(since 4.4)*: Returns the object's Java methods and their signatures as an `Array` of dictionaries, in the same format as `Object.get_method_list`.
- `get_java_parent_class() -> JavaClass const` *(since 4.4)*: Returns a `JavaClass` representing the Java parent class of this class.
- `has_java_method(method: StringName) -> bool const` *(since 4.6)*: Returns `true` if the given `method` name exists in the object's Java methods.

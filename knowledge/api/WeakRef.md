# WeakRef (Godot 4.8)

Inherits: `RefCounted`

Holds an `Object`. If the object is `RefCounted`, it doesn't update the reference count.

## Methods

- `get_ref() -> Variant const`: Returns the `Object` this weakref is referring to. Returns `null` if that object no longer exists.

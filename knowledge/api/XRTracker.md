# XRTracker (Godot 4.8)

Inherits: `RefCounted`
New in 4.3

A tracked object.

## Properties

- `description: String = ""`: The description of this tracker.
- `name: StringName = &"Unknown"`: The unique name of this tracker. The trackers that are available differ between various XR runtimes and can often be configured by the user. Godot maintains a number of reserved names that it expects the `XRInterface` to implement if applicable:
- `type: int = 128`: The type of tracker.

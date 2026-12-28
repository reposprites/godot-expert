# MissingResource (Godot 4.8)

Inherits: `Resource`

An internal editor class intended for keeping the data of unrecognized resources.

## Properties

- `original_class: String`: The name of the class this resource was supposed to be (see `Object.get_class`).
- `recording_properties: bool`: If set to `true`, allows new properties to be added on top of the existing ones with `Object.set`.

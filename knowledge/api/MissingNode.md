# MissingNode (Godot 4.8)

Inherits: `Node`

An internal editor class intended for keeping the data of unrecognized nodes.

## Properties

- `original_class: String`: The name of the class this node was supposed to be (see `Object.get_class`).
- `original_scene: String` *(since 4.3)*: Returns the path of the scene this node was instance of originally.
- `recording_properties: bool`: If `true`, allows new properties to be set along with existing ones. If `false`, only existing properties' values can be set, and new properties cannot be added.
- `recording_signals: bool` *(since 4.6)*: If `true`, allows new signals to be connected to along with existing ones. If `false`, only existing signals can be connected to, and new signals cannot be added.

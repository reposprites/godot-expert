# XRFaceModifier3D (Godot 4.8)

Inherits: `Node3D`
New in 4.3

A node for driving standard face meshes from `XRFaceTracker` weights.

## Properties

- `face_tracker: StringName = &"/user/face_tracker"`: The `XRFaceTracker` path.
- `target: NodePath = NodePath("")`: The `NodePath` of the face `MeshInstance3D`.

# ConcavePolygonShape3D (Godot 4.8)

Inherits: `Shape3D`

A 3D trimesh shape used for physics collision.

## Properties

- `backface_collision: bool = false`: If set to `true`, collisions occur on both sides of the concave shape faces. Otherwise they occur only along the face normals.

## Methods

- `get_faces() -> PackedVector3Array const`: Returns the faces of the trimesh shape as an array of vertices. The array (of length divisible by three) is naturally divided into triples; each triple of vertices defines a triangle.
- `set_faces(faces: PackedVector3Array) -> void`: Sets the faces of the trimesh shape from an array of vertices. The `faces` array should be composed of triples such that each triple of vertices defines a triangle.

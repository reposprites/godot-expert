# TriangleMesh (Godot 4.8)

Inherits: `RefCounted`

Triangle geometry for efficient, physicsless intersection queries.

## Methods

- `create_from_faces(faces: PackedVector3Array) -> bool` *(since 4.5)*: Creates the BVH tree from an array of faces. Each 3 vertices of the input `faces` array represent one triangle (face).
- `get_faces() -> PackedVector3Array const` *(since 4.5)*: Returns a copy of the geometry faces. Each 3 vertices of the array represent one triangle (face).
- `intersect_ray(begin: Vector3, dir: Vector3) -> Dictionary const` *(since 4.5)*: Tests for intersection with a ray starting at `begin` and facing `dir` and extending toward infinity.
- `intersect_segment(begin: Vector3, end: Vector3) -> Dictionary const` *(since 4.5)*: Tests for intersection with a segment going from `begin` to `end`.

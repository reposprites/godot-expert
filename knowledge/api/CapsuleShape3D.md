# CapsuleShape3D (Godot 4.8)

Inherits: `Shape3D`

A 3D capsule shape used for physics collision.

## Properties

- `height: float = 2.0`: The capsule's full height, including the hemispheres.
- `mid_height: float` *(since 4.5)*: The capsule's height, excluding the hemispheres. This is the height of the central cylindrical part in the middle of the capsule, and is the distance between the centers of the two hemispheres. This is a wrapper for `height`.
- `radius: float = 0.5`: The capsule's radius.

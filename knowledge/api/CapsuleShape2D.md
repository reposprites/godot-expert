# CapsuleShape2D (Godot 4.8)

Inherits: `Shape2D`

A 2D capsule shape used for physics collision.

## Properties

- `height: float = 30.0`: The capsule's full height, including the semicircles.
- `mid_height: float` *(since 4.5)*: The capsule's height, excluding the semicircles. This is the height of the central rectangular part in the middle of the capsule, and is the distance between the centers of the two semicircles. This is a wrapper for `height`.
- `radius: float = 10.0`: The capsule's radius.

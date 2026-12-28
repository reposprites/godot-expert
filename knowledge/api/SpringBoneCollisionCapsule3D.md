# SpringBoneCollisionCapsule3D (Godot 4.8)

Inherits: `SpringBoneCollision3D`
New in 4.4

A capsule shape collision that interacts with `SpringBoneSimulator3D`.

## Properties

- `height: float = 0.5`: The capsule's full height, including the hemispheres.
- `inside: bool = false`: If `true`, the collision acts to trap the joint within the collision.
- `mid_height: float` *(since 4.5)*: The capsule's height, excluding the hemispheres. This is the height of the central cylindrical part in the middle of the capsule, and is the distance between the centers of the two hemispheres. This is a wrapper for `height`.
- `radius: float = 0.1`: The capsule's radius.

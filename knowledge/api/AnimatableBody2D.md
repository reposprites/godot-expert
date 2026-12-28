# AnimatableBody2D (Godot 4.8)

Inherits: `StaticBody2D`

A 2D physics body that can't be moved by external forces. When moved manually, it affects other bodies in its path.

## Properties

- `sync_to_physics: bool = true`: If `true`, the body's movement will be synchronized to the physics frame. This is useful when animating movement via `AnimationPlayer`, for example on moving platforms. Do `not` use together with `PhysicsBody2D.move_and_collide`.

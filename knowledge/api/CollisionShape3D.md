# CollisionShape3D (Godot 4.8)

Inherits: `Node3D`

A node that provides a `Shape3D` to a `CollisionObject3D` parent.

## Properties

- `debug_color: Color = Color(0, 0, 0, 0)` *(since 4.4)*: The collision shape color that is displayed in the editor, or in the running project if `Debug > Visible Collision Shapes` is checked at the top of the editor.
- `debug_fill: bool = true` *(since 4.4)*: If `true`, when the shape is displayed, it will show a solid fill color in addition to its wireframe.
- `disabled: bool = false`: A disabled collision shape has no effect in the world. This property should be changed with `Object.set_deferred`.
- `shape: Shape3D`: The actual shape owned by this collision shape.

## Methods

- `make_convex_from_siblings() -> void`: Sets the collision shape's shape to the addition of all its convexed `MeshInstance3D` siblings geometry.
- `resource_changed(resource: Resource) -> void` **deprecated** Use `Resource.changed` instead.: This method does nothing.

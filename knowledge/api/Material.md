# Material (Godot 4.8)

Inherits: `Resource`

Virtual base class for applying visual properties to an object, such as color and roughness.

## Properties

- `next_pass: Material`: Sets the `Material` to be used for the next pass. This renders the object again using a different material.
- `render_priority: int`: Sets the render priority for objects in 3D scenes. Higher priority objects will be sorted in front of lower priority objects. In other words, all objects with `render_priority` `1` will render on top of all objects with `render_priority` `0`.

## Methods

- `_can_do_next_pass() -> bool virtual const`: Only exposed for the purpose of overriding. You cannot call this function directly. Used internally to determine if `next_pass` should be shown in the editor or not.
- `_can_use_render_priority() -> bool virtual const`: Only exposed for the purpose of overriding. You cannot call this function directly. Used internally to determine if `render_priority` should be shown in the editor or not.
- `_get_shader_mode() -> int virtual required const`: Only exposed for the purpose of overriding. You cannot call this function directly. Used internally by various editor tools.
- `_get_shader_rid() -> RID virtual required const`: Only exposed for the purpose of overriding. You cannot call this function directly. Used internally by various editor tools. Used to access the RID of the `Material`'s `Shader`.
- `create_placeholder() -> Resource const`: Creates a placeholder version of this resource (`PlaceholderMaterial`).
- `inspect_native_shader_code() -> void`: Only available when running in the editor. Opens a popup that visualizes the generated shader code, including all variants and internal shader code. See also `Shader.inspect_native_shader_code`.

## Constants

- `RENDER_PRIORITY_MAX = 127`: Maximum value for the `render_priority` parameter.
- `RENDER_PRIORITY_MIN = -128`: Minimum value for the `render_priority` parameter.

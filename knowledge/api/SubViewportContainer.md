# SubViewportContainer (Godot 4.8)

Inherits: `Container`

A container used for displaying the contents of a `SubViewport`.

## Properties

- `focus_mode: int = 1` *(since 4.2)*
- `mouse_target: bool = false` *(since 4.4)*: Configure, if either the `SubViewportContainer` or alternatively the `Control` nodes of its `SubViewport` children should be available as targets of mouse-related functionalities, like identifying the drop target in drag-and-drop operations or cursor shape of hovered `Control` node.
- `stretch: bool = false`: If `true`, the sub-viewport will be automatically resized to the control's size.
- `stretch_shrink: int = 1`: Divides the sub-viewport's effective resolution by this value while preserving its scale. This can be used to speed up rendering.

## Methods

- `_propagate_input_event(event: InputEvent) -> bool virtual const` *(since 4.2)*: Virtual method to be implemented by the user. If it returns `true`, the `event` is propagated to `SubViewport` children. Propagation doesn't happen if it returns `false`. If the function is not implemented, all events are propagated to SubViewports.

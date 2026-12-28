# ButtonGroup (Godot 4.8)

Inherits: `Resource`

A group of buttons that doesn't allow more than one button to be pressed at a time.

## Properties

- `allow_unpress: bool = false` *(since 4.1)*: If `true`, it is possible to unpress all buttons in this `ButtonGroup`.
- `resource_local_to_scene: bool = true`

## Methods

- `get_buttons() -> BaseButton[]`: Returns an `Array` of `Button`s who have this as their `ButtonGroup` (see `BaseButton.button_group`).
- `get_pressed_button() -> BaseButton`: Returns the current pressed button.

## Signals

- `pressed(button: BaseButton)`: Emitted when one of the buttons of the group is pressed.

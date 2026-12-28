# InputEvent (Godot 4.8)

Inherits: `Resource`

Abstract base class for input events.

## Properties

- `device: int = 0`: The event's device ID.

## Methods

- `accumulate(with_event: InputEvent) -> bool`: Returns `true` if the given input event and this input event can be added together (only for events of type `InputEventMouseMotion`).
- `as_text() -> String const`: Returns a `String` representation of the event.
- `get_action_strength(action: StringName, exact_match: bool = false) -> float const`: Returns a value between `0.0` and `1.0` depending on the given action's state. Useful for getting the value of events of type `InputEventJoypadMotion`.
- `is_action(action: StringName, exact_match: bool = false) -> bool const`: Returns `true` if this input event matches a pre-defined action of any type.
- `is_action_pressed(action: StringName, allow_echo: bool = false, exact_match: bool = false) -> bool const`: Returns `true` if the given action matches this event and is being pressed (and is not an echo event for `InputEventKey` events, unless `allow_echo` is `true`). Not relevant for events of type `InputEventMouseMotion` or `InputEventScreenDrag`.
- `is_action_released(action: StringName, exact_match: bool = false) -> bool const`: Returns `true` if the given action matches this event and is released (i.e. not pressed). Not relevant for events of type `InputEventMouseMotion` or `InputEventScreenDrag`.
- `is_action_type() -> bool const`: Returns `true` if this input event's type is one that can be assigned to an input action: `InputEventKey`, `InputEventMouseButton`, `InputEventJoypadButton`, `InputEventJoypadMotion`, `InputEventAction`. Returns `false` for all other input event types.
- `is_canceled() -> bool const` *(since 4.1)*: Returns `true` if this input event has been canceled.
- `is_echo() -> bool const`: Returns `true` if this input event is an echo event (only for events of type `InputEventKey`). An echo event is a repeated key event sent when the user is holding down the key. Any other event type returns `false`.
- `is_match(event: InputEvent, exact_match: bool = true) -> bool const`: Returns `true` if the specified `event` matches this event. Only valid for action events, which include key (`InputEventKey`), button (`InputEventMouseButton` or `InputEventJoypadButton`), axis `InputEventJoypadMotion`, and action (`InputEventAction`) events.
- `is_pressed() -> bool const`: Returns `true` if this input event is pressed. Not relevant for events of type `InputEventMouseMotion` or `InputEventScreenDrag`.
- `is_released() -> bool const` *(since 4.1)*: Returns `true` if this input event is released. Not relevant for events of type `InputEventMouseMotion` or `InputEventScreenDrag`.
- `xformed_by(xform: Transform2D, local_ofs: Vector2 = Vector2(0, 0)) -> InputEvent const`: Returns a copy of the given input event which has been offset by `local_ofs` and transformed by `xform`. Relevant for events of type `InputEventMouseButton`, `InputEventMouseMotion`, `InputEventScreenTouch`, `InputEventScreenDrag`, `InputEventMagnifyGesture` and `InputEventPanGesture`.

## Constants

- `DEVICE_ID_EMULATION = -1` *(since 4.3)*: Device ID used for emulated mouse input from a touchscreen, or for emulated touch input from a mouse. This can be used to distinguish emulated mouse input from physical mouse input, or emulated touch input from physical touch input.
- `DEVICE_ID_KEYBOARD = 16` *(since 4.7)*: Device ID used for input from a keyboard. This can be used to distinguish keyboard input events from joypad input events.
- `DEVICE_ID_MOUSE = 32` *(since 4.7)*: Device ID used for input from a mouse. This can be used to distinguish mouse input events from joypad input events.

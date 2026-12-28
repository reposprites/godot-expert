# BaseButton (Godot 4.8)

Inherits: `Control`

Abstract base class for GUI buttons.

## Properties

- `action_mode: int = 1`: Determines when the button is considered clicked.
- `button_group: ButtonGroup`: The `ButtonGroup` associated with the button. Not to be confused with node groups.
- `button_mask: int = 1`: Binary mask to choose which mouse buttons this button will respond to.
- `button_pressed: bool = false`: If `true`, the button's state is pressed. Means the button is pressed down or toggled (if `toggle_mode` is active). Only works if `toggle_mode` is `true`.
- `disabled: bool = false`: If `true`, the button is in disabled state and can't be clicked or toggled.
- `focus_mode: int = 2`
- `keep_pressed_outside: bool = false`: If `true`, the button stays pressed when moving the cursor outside the button while pressing it.
- `shortcut: Shortcut`: `Shortcut` associated to the button.
- `shortcut_feedback: bool = true`: If `true`, the button will highlight for a short amount of time when its shortcut is activated. If `false` and `toggle_mode` is `false`, the shortcut will activate without any visual feedback.
- `shortcut_in_tooltip: bool = true`: If `true`, the button will add information about its shortcut in the tooltip. This includes the shortcut's events and its `Resource.resource_name`. If both events and name are empty, the shortcut will not be included.
- `toggle_mode: bool = false`: If `true`, the button is in toggle mode. Makes the button flip state between pressed and unpressed each time its area is clicked.

## Methods

- `_pressed() -> void virtual`: Called when the button is pressed. If you need to know the button's pressed state (and `toggle_mode` is active), use `_toggled` instead.
- `_toggled(toggled_on: bool) -> void virtual`: Called when the button is toggled (only if `toggle_mode` is active).
- `get_draw_mode() -> int const`: Returns the visual state used to draw the button. This is useful mainly when implementing your own draw code by either overriding _draw() or connecting to "draw" signal. The visual state of the button is defined by the `DrawMode` enum.
- `is_hovered() -> bool const`: Returns `true` if the mouse has entered the button and has not left it yet.
- `press() -> void` *(since 4.8)*: Presses the button. This causes the corresponding virtual method to be called and the corresponding signal to be emitted, depending on `toggle_mode`. If `disabled` is `true`, nothing happens.
- `set_pressed_no_signal(pressed: bool) -> void`: Changes the `button_pressed` state of the button, without emitting `toggled`. Use when you just want to change the state of the button without sending the pressed event (e.g. when initializing scene). Only works if `toggle_mode` is `true`.

## Signals

- `button_down()`: Emitted when the button starts being held down.
- `button_up()`: Emitted when the button stops being held down.
- `pressed()`: Emitted when the button is toggled or pressed. This is on `button_down` if `action_mode` is `ACTION_MODE_BUTTON_PRESS` and on `button_up` otherwise.
- `toggled(toggled_on: bool)`: Emitted when the button was just toggled between pressed and normal states (only if `toggle_mode` is active). The new state is contained in the `toggled_on` argument.

## Constants

- `DRAW_NORMAL = 0 [DrawMode]`: The normal state (i.e. not pressed, not hovered, not toggled and enabled) of buttons.
- `DRAW_PRESSED = 1 [DrawMode]`: The state of buttons are pressed.
- `DRAW_HOVER = 2 [DrawMode]`: The state of buttons are hovered.
- `DRAW_DISABLED = 3 [DrawMode]`: The state of buttons are disabled.
- `DRAW_HOVER_PRESSED = 4 [DrawMode]`: The state of buttons are both hovered and pressed.
- `ACTION_MODE_BUTTON_PRESS = 0 [ActionMode]`: Require just a press to consider the button clicked.
- `ACTION_MODE_BUTTON_RELEASE = 1 [ActionMode]`: Require a press and a subsequent release before considering the button clicked.

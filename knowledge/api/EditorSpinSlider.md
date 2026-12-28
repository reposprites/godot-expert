# EditorSpinSlider (Godot 4.8)

Inherits: `Range`

Godot editor's control for editing numeric values.

## Properties

- `control_state: int = 0` *(since 4.6)*: The state in which the control used to manipulate the value will be.
- `deferred_drag_mode: bool = false` *(since 4.7)*: If `true`, changing via dragging is applied only at the end of the input (for example, when the user releases a mouse button).
- `editing_integer: bool = false` *(since 4.4)*: If `true`, the `EditorSpinSlider` is considered to be editing an integer value. If `false`, the `EditorSpinSlider` is considered to be editing a floating-point value. This is used to determine whether a slider should be drawn by default. The slider is only drawn for floats; integers use up-down arrows similar to `SpinBox` instead, unless `control_state` is set to `CONTROL_STATE_PREFER_SLIDER`. It will also use `EditorSettings.interface/inspector/integer_drag_speed` instead of `EditorSettings.interface/inspector/float_drag_speed` if the slider is available.
- `flat: bool = false`: If `true`, the slider will not draw background.
- `focus_mode: int = 2`
- `hide_slider: bool = false` **deprecated** Use `control_state` instead.: If `true`, the slider and up/down arrows are hidden.
- `label: String = ""`: The text that displays to the left of the value.
- `read_only: bool = false`: If `true`, the slider can't be interacted with.
- `size_flags_vertical: int = 1`
- `step: float = 1.0`
- `suffix: String = ""`: The suffix to display after the value (in a faded color). This should generally be a plural word. You may have to use an abbreviation if the suffix is too long to be displayed.

## Signals

- `grabbed()`: Emitted when the spinner/slider is grabbed.
- `ungrabbed()`: Emitted when the spinner/slider is ungrabbed.
- `updown_pressed()` *(since 4.4)*: Emitted when the updown button is pressed.
- `value_focus_entered()`: Emitted when the value form gains focus.
- `value_focus_exited()`: Emitted when the value form loses focus.

## Constants

- `CONTROL_STATE_DEFAULT = 0 [ControlState]` *(since 4.6)*: The type of control used will depend on the value of `editing_integer`. Up-down arrows if `true`, a slider if `false`.
- `CONTROL_STATE_PREFER_SLIDER = 1 [ControlState]` *(since 4.6)*: A slider will always be used, even if `editing_integer` is enabled.
- `CONTROL_STATE_HIDE = 2 [ControlState]` *(since 4.6)*: Neither the up-down arrows nor the slider will be shown.

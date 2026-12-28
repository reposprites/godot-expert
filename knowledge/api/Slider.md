# Slider (Godot 4.8)

Inherits: `Range`

Abstract base class for sliders.

## Properties

- `editable: bool = true`: If `true`, the slider can be interacted with. If `false`, the value can be changed only by code.
- `focus_mode: int = 2`
- `scrollable: bool = true`: If `true`, the value can be changed using the mouse wheel.
- `step: float = 1.0`
- `tick_count: int = 0`: Number of ticks displayed on the slider, including border ticks. Ticks are uniformly-distributed value markers.
- `ticks_on_borders: bool = false`: If `true`, the slider will display ticks for minimum and maximum values.
- `ticks_position: int = 0` *(since 4.5)*: Sets the position of the ticks. See `TickPosition` for details.

## Signals

- `drag_ended(value_changed: bool)`: Emitted when the grabber stops being dragged. If `value_changed` is `true`, `Range.value` is different from the value when the dragging was started.
- `drag_started()`: Emitted when the grabber starts being dragged. This is emitted before the corresponding `Range.value_changed` signal.

## Constants

- `TICK_POSITION_BOTTOM_RIGHT = 0 [TickPosition]` *(since 4.5)*: Places the ticks at the bottom of the `HSlider`, or right of the `VSlider`.
- `TICK_POSITION_TOP_LEFT = 1 [TickPosition]` *(since 4.5)*: Places the ticks at the top of the `HSlider`, or left of the `VSlider`.
- `TICK_POSITION_BOTH = 2 [TickPosition]` *(since 4.5)*: Places the ticks at the both sides of the slider.
- `TICK_POSITION_CENTER = 3 [TickPosition]` *(since 4.5)*: Places the ticks at the center of the slider.

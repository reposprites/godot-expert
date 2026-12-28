# ScrollBar (Godot 4.8)

Inherits: `Range`

Abstract base class for scrollbars.

## Properties

- `custom_step: float = -1.0`: Overrides the step used when clicking increment and decrement buttons or when using arrow keys when the `ScrollBar` is focused.
- `focus_mode: int = 3` *(since 4.5)*
- `step: float = 0.0`

## Signals

- `scrolling()`: Emitted when the scrollbar is being scrolled.

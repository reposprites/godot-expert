# ProgressBar (Godot 4.8)

Inherits: `Range`

A control used for visual representation of a percentage.

## Properties

- `editor_preview_indeterminate: bool` *(since 4.3)*: If `false`, the `indeterminate` animation will be paused in the editor.
- `fill_mode: int = 0`: The fill direction. See `FillMode` for possible values.
- `indeterminate: bool = false` *(since 4.3)*: When set to `true`, the progress bar indicates that something is happening with an animation, but does not show the fill percentage or value.
- `show_percentage: bool = true`: If `true`, the fill percentage is displayed on the bar.

## Constants

- `FILL_BEGIN_TO_END = 0 [FillMode]`: The progress bar fills from begin to end horizontally, according to the language direction. If `Control.is_layout_rtl` returns `false`, it fills from left to right, and if it returns `true`, it fills from right to left.
- `FILL_END_TO_BEGIN = 1 [FillMode]`: The progress bar fills from end to begin horizontally, according to the language direction. If `Control.is_layout_rtl` returns `false`, it fills from right to left, and if it returns `true`, it fills from left to right.
- `FILL_TOP_TO_BOTTOM = 2 [FillMode]`: The progress fills from top to bottom.
- `FILL_BOTTOM_TO_TOP = 3 [FillMode]`: The progress fills from bottom to top.

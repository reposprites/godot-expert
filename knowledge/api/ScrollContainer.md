# ScrollContainer (Godot 4.8)

Inherits: `Container`

A container used to provide scrollbars to a child control when needed.

## Properties

- `clip_contents: bool = true`
- `draw_focus_border: bool = false` *(since 4.4)*: If `true`, `focus` is drawn when the ScrollContainer or one of its descendant nodes is focused.
- `follow_focus: bool = false`: If `true`, the ScrollContainer will automatically scroll to focused children (including indirect children) to make sure they are fully visible.
- `horizontal_scroll_mode: int = 1`: Controls whether horizontal scrollbar can be used and when it should be visible.
- `propagate_maximum_size: bool = false` *(since 4.7)*
- `scroll_deadzone: int = 0`: Deadzone for touch scrolling. Lower deadzone makes the scrolling more sensitive.
- `scroll_hint_mode: int = 0` *(since 4.6)*: The way which scroll hints (indicators that show that the content can still be scrolled in a certain direction) will be shown.
- `scroll_horizontal: int = 0`: The current horizontal scroll value.
- `scroll_horizontal_by_default: bool = false` *(since 4.7)*: If `true`, the mouse wheel scrolls the view horizontally, and holding `Shift` scrolls vertically.
- `scroll_horizontal_custom_step: float = -1.0` *(since 4.1)*: Overrides the `ScrollBar.custom_step` used when clicking the internal scroll bar's horizontal increment and decrement buttons or when using arrow keys when the `ScrollBar` is focused.
- `scroll_vertical: int = 0`: The current vertical scroll value.
- `scroll_vertical_custom_step: float = -1.0` *(since 4.1)*: Overrides the `ScrollBar.custom_step` used when clicking the internal scroll bar's vertical increment and decrement buttons or when using arrow keys when the `ScrollBar` is focused.
- `tile_scroll_hint: bool = false` *(since 4.6)*: If `true`, the scroll hint texture will be tiled instead of stretched. See `scroll_hint_mode`.
- `vertical_scroll_mode: int = 1`: Controls whether vertical scrollbar can be used and when it should be visible.

## Methods

- `ensure_control_visible(control: Control) -> void`: Ensures the given `control` is visible (must be a direct or indirect child of the ScrollContainer). Used by `follow_focus`.
- `get_h_scroll_bar() -> HScrollBar`: Returns the horizontal scrollbar `HScrollBar` of this `ScrollContainer`.
- `get_v_scroll_bar() -> VScrollBar`: Returns the vertical scrollbar `VScrollBar` of this `ScrollContainer`.

## Signals

- `scroll_ended()`: Emitted when scrolling stops when dragging the scrollable area `with a touch event`. This signal is `not` emitted when scrolling by dragging the scrollbar, scrolling with the mouse wheel or scrolling with keyboard/gamepad events.
- `scroll_started()`: Emitted when scrolling starts when dragging the scrollable area `with a touch event`. This signal is `not` emitted when scrolling by dragging the scrollbar, scrolling with the mouse wheel or scrolling with keyboard/gamepad events.

## Constants

- `SCROLL_MODE_DISABLED = 0 [ScrollMode]`: Scrolling disabled, scrollbar will be invisible.
- `SCROLL_MODE_AUTO = 1 [ScrollMode]`: Scrolling enabled, scrollbar will be visible only if necessary, i.e. container's content is bigger than the container.
- `SCROLL_MODE_SHOW_ALWAYS = 2 [ScrollMode]`: Scrolling enabled, scrollbar will be always visible.
- `SCROLL_MODE_SHOW_NEVER = 3 [ScrollMode]`: Scrolling enabled, scrollbar will be hidden.
- `SCROLL_MODE_RESERVE = 4 [ScrollMode]` *(since 4.4)*: Combines `SCROLL_MODE_AUTO` and `SCROLL_MODE_SHOW_ALWAYS`. The scrollbar is only visible if necessary, but the content size is adjusted as if it was always visible. It's useful for ensuring that content size stays the same regardless if the scrollbar is visible.
- `SCROLL_MODE_MAXIMIZE_FIRST = 5 [ScrollMode]` *(since 4.7)*: Behaves like `SCROLL_MODE_AUTO`, but makes the `ScrollContainer` report a minimum size based on its content (limited by `Control.custom_maximum_size` when set on the corresponding axis). This allows it to grow first and only start scrolling once constrained.
- `SCROLL_HINT_MODE_DISABLED = 0 [ScrollHintMode]` *(since 4.6)*: Scroll hints will never be shown.
- `SCROLL_HINT_MODE_ALL = 1 [ScrollHintMode]` *(since 4.6)*: Scroll hints will be shown at the top and bottom (if vertical), or left and right (if horizontal).
- `SCROLL_HINT_MODE_TOP_AND_LEFT = 2 [ScrollHintMode]` *(since 4.6)*: Scroll hints will be shown at the top (if vertical), or the left (if horizontal).
- `SCROLL_HINT_MODE_BOTTOM_AND_RIGHT = 3 [ScrollHintMode]` *(since 4.6)*: Scroll hints will be shown at the bottom (if horizontal), or the right (if horizontal).
- `SCROLL_HINT_MODE_TOP_AND_BOTTOM = 4 [ScrollHintMode]` *(since 4.8)*: Scroll hints will be shown at the top and bottom.
- `SCROLL_HINT_MODE_LEFT_AND_RIGHT = 5 [ScrollHintMode]` *(since 4.8)*: Scroll hints will be shown on the left and right.
- `SCROLL_HINT_MODE_TOP = 6 [ScrollHintMode]` *(since 4.8)*: Scroll hint will be shown at the top.
- `SCROLL_HINT_MODE_BOTTOM = 7 [ScrollHintMode]` *(since 4.8)*: Scroll hint will be shown at the bottom.
- `SCROLL_HINT_MODE_LEFT = 8 [ScrollHintMode]` *(since 4.8)*: Scroll hint will be shown on the left.
- `SCROLL_HINT_MODE_RIGHT = 9 [ScrollHintMode]` *(since 4.8)*: Scroll hint will be shown on the right.

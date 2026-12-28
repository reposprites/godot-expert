# TabBar (Godot 4.8)

Inherits: `Control`

A control that provides a horizontal bar with tabs.

## Properties

- `clip_tabs: bool = true`: If `true`, tabs overflowing this node's width will be hidden, displaying two navigation buttons instead. Otherwise, this node's minimum size is updated so that all tabs are visible.
- `close_with_middle_mouse: bool = true` *(since 4.5)*: If `true`, middle-clicking on a tab will emit the `tab_close_pressed` signal.
- `current_tab: int = -1`: The index of the current selected tab. A value of `-1` means that no tab is selected and can only be set when `deselect_enabled` is `true` or if all tabs are hidden or disabled.
- `deselect_enabled: bool = false` *(since 4.3)*: If `true`, all tabs can be deselected so that no tab is selected. Click on the current tab to deselect it.
- `drag_to_rearrange_enabled: bool = false`: If `true`, tabs can be rearranged with mouse drag.
- `focus_mode: int = 2` *(since 4.2)*
- `max_tab_width: int = 0`: Sets the maximum width which all tabs should be limited to. Unlimited if set to `0`.
- `scroll_to_selected: bool = true`: If `true`, the tab offset will be changed to keep the currently selected tab visible.
- `scrolling_enabled: bool = true`: if `true`, the mouse's scroll wheel can be used to navigate the scroll view.
- `select_with_rmb: bool = false`: If `true`, enables selecting a tab with the right mouse button.
- `switch_on_drag_hover: bool = true` *(since 4.6)*: If `true`, hovering over a tab while dragging something will switch to that tab. Does not have effect when hovering another tab to rearrange. The delay for when this happens is dictated by `hover_switch_wait_msec`.
- `tab_alignment: int = 0`: The horizontal alignment of the tabs.
- `tab_close_display_policy: int = 0`: When the close button will appear on the tabs.
- `tab_count: int = 0`: The number of tabs currently in the bar.
- `tab_sizing: int = 0` *(since 4.8)*: The sizing strategy used to determine tab widths.
- `tab_{index}/disabled: bool = false` *(since 4.7)*: If `true`, the tab at `index` is disabled.
- `tab_{index}/icon: Texture2D` *(since 4.7)*: If `true`, the tab at `index` is hidden.
- `tab_{index}/title: String = ""` *(since 4.7)*: The title text of the tab at `index`.
- `tab_{index}/tooltip: String = ""` *(since 4.7)*: The tooltip text of the tab at `index`.
- `tabs_rearrange_group: int = -1`: `TabBar`s with the same rearrange group ID will allow dragging the tabs between them. Enable drag with `drag_to_rearrange_enabled`.

## Methods

- `add_tab(title: String = "", icon: Texture2D = null) -> void`: Adds a new tab.
- `clear_tabs() -> void`: Clears all tabs.
- `ensure_tab_visible(idx: int) -> void`: Moves the scroll view to make the tab visible.
- `get_offset_buttons_visible() -> bool const`: Returns `true` if the offset buttons (the ones that appear when there's not enough space for all tabs) are visible.
- `get_previous_tab() -> int const`: Returns the previously active tab index.
- `get_tab_button_icon(tab_idx: int) -> Texture2D const`: Returns the icon for the right button of the tab at index `tab_idx` or `null` if the right button has no icon.
- `get_tab_icon(tab_idx: int) -> Texture2D const`: Returns the icon for the tab at index `tab_idx` or `null` if the tab has no icon.
- `get_tab_icon_max_width(tab_idx: int) -> int const` *(since 4.1)*: Returns the maximum allowed width of the icon for the tab at index `tab_idx`.
- `get_tab_idx_at_point(point: Vector2) -> int const`: Returns the index of the tab at local coordinates `point`. Returns `-1` if the point is outside the control boundaries or if there's no tab at the queried position.
- `get_tab_language(tab_idx: int) -> String const`: Returns tab title language code.
- `get_tab_metadata(tab_idx: int) -> Variant const` *(since 4.1)*: Returns the metadata value set to the tab at index `tab_idx` using `set_tab_metadata`. If no metadata was previously set, returns `null` by default.
- `get_tab_offset() -> int const`: Returns the number of hidden tabs offsetted to the left.
- `get_tab_rect(tab_idx: int) -> Rect2 const`: Returns tab `Rect2` with local position and size.
- `get_tab_text_direction(tab_idx: int) -> int const`: Returns tab title text base writing direction.
- `get_tab_title(tab_idx: int) -> String const`: Returns the title of the tab at index `tab_idx`.
- `get_tab_tooltip(tab_idx: int) -> String const` *(since 4.3)*: Returns the tooltip text of the tab at index `tab_idx`.
- `is_tab_disabled(tab_idx: int) -> bool const`: Returns `true` if the tab at index `tab_idx` is disabled.
- `is_tab_hidden(tab_idx: int) -> bool const`: Returns `true` if the tab at index `tab_idx` is hidden.
- `move_tab(from: int, to: int) -> void`: Moves a tab from `from` to `to`.
- `remove_tab(tab_idx: int) -> void`: Removes the tab at index `tab_idx`.
- `select_next_available() -> bool` *(since 4.2)*: Selects the first available tab with greater index than the currently selected. Returns `true` if tab selection changed.
- `select_previous_available() -> bool` *(since 4.2)*: Selects the first available tab with lower index than the currently selected. Returns `true` if tab selection changed.
- `set_tab_button_icon(tab_idx: int, icon: Texture2D) -> void`: Sets an `icon` for the button of the tab at index `tab_idx` (located to the right, before the close button), making it visible and clickable (See `tab_button_pressed`). Giving it a `null` value will hide the button.
- `set_tab_disabled(tab_idx: int, disabled: bool) -> void`: If `disabled` is `true`, disables the tab at index `tab_idx`, making it non-interactable.
- `set_tab_hidden(tab_idx: int, hidden: bool) -> void`: If `hidden` is `true`, hides the tab at index `tab_idx`, making it disappear from the tab area.
- `set_tab_icon(tab_idx: int, icon: Texture2D) -> void`: Sets an `icon` for the tab at index `tab_idx`.
- `set_tab_icon_max_width(tab_idx: int, width: int) -> void` *(since 4.1)*: Sets the maximum allowed width of the icon for the tab at index `tab_idx`. This limit is applied on top of the default size of the icon and on top of `icon_max_width`. The height is adjusted according to the icon's ratio.
- `set_tab_language(tab_idx: int, language: String) -> void`: Sets the language code of the title for the tab at index `tab_idx` to `language`. This is used for line-breaking and text shaping algorithms. If `language` is empty, the current locale is used.
- `set_tab_metadata(tab_idx: int, metadata: Variant) -> void` *(since 4.1)*: Sets the metadata value for the tab at index `tab_idx`, which can be retrieved later using `get_tab_metadata`.
- `set_tab_text_direction(tab_idx: int, direction: int) -> void`: Sets tab title base writing direction.
- `set_tab_title(tab_idx: int, title: String) -> void`: Sets a `title` for the tab at index `tab_idx`.
- `set_tab_tooltip(tab_idx: int, tooltip: String) -> void` *(since 4.3)*: Sets a `tooltip` for tab at index `tab_idx`.

## Signals

- `active_tab_rearranged(idx_to: int)`: Emitted when the active tab is rearranged via mouse drag. See `drag_to_rearrange_enabled`.
- `tab_button_pressed(tab: int)`: Emitted when a tab's right button is pressed. See `set_tab_button_icon`.
- `tab_changed(tab: int)`: Emitted when switching to another tab.
- `tab_clicked(tab: int)`: Emitted when a tab is clicked, even if it is the current tab.
- `tab_close_pressed(tab: int)`: Emitted when a tab's close button is pressed or, if `close_with_middle_mouse` is `true`, when middle-clicking on a tab.
- `tab_hovered(tab: int)`: Emitted when a tab is hovered by the mouse.
- `tab_rmb_clicked(tab: int)`: Emitted when a tab is right-clicked.
- `tab_selected(tab: int)`: Emitted when a tab is selected via click, directional input, or script, even if it is the current tab.

## Constants

- `ALIGNMENT_LEFT = 0 [AlignmentMode]`: Aligns tabs to the left.
- `ALIGNMENT_CENTER = 1 [AlignmentMode]`: Aligns tabs in the middle.
- `ALIGNMENT_RIGHT = 2 [AlignmentMode]`: Aligns tabs to the right.
- `ALIGNMENT_MAX = 3 [AlignmentMode]`: Represents the size of the `AlignmentMode` enum.
- `TAB_SIZING_FIT_CONTENT = 0 [SizingMode]` *(since 4.8)*: Size tabs individually according to the size of their content.
- `TAB_SIZING_UNIFORM = 1 [SizingMode]` *(since 4.8)*: Size tabs uniformly, with the widest tab determining the size of all tabs. This may trigger clipping sooner than other sizing modes due to increased tab sizes.
- `TAB_SIZING_JUSTIFY = 2 [SizingMode]` *(since 4.8)*: Size tabs individually according to their content, expanding to the full width of the tab bar.
- `TAB_SIZING_EXPAND = 3 [SizingMode]` *(since 4.8)*: Size tabs equally, expanding to the full width of the tab bar if there is room, otherwise fall back to `TAB_SIZING_FIT_CONTENT`.
- `TAB_SIZING_MAX = 4 [SizingMode]` *(since 4.8)*: Represents the size of the `SizingMode` enum.
- `CLOSE_BUTTON_SHOW_NEVER = 0 [CloseButtonDisplayPolicy]`: Never show the close buttons.
- `CLOSE_BUTTON_SHOW_ACTIVE_ONLY = 1 [CloseButtonDisplayPolicy]`: Only show the close button on the currently active tab.
- `CLOSE_BUTTON_SHOW_ALWAYS = 2 [CloseButtonDisplayPolicy]`: Show the close button on all tabs.
- `CLOSE_BUTTON_MAX = 3 [CloseButtonDisplayPolicy]`: Represents the size of the `CloseButtonDisplayPolicy` enum.
